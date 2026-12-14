"""
Traceability check for the factory tree: Skills ↔ records ↔ paths.

Every record (real or placeholder) opens with a ```factory-record block naming the Skills that
create, change, review and read it. This script checks, from the files alone:

1. every record block has all its fields, and its `path` is where the file actually is; every
   placeholder explains its purpose, what it accomplishes, how to build it, what it looks like
   and how it is checked;
2. every Skill a record names exists in governance/skills/;
3. every Skill is named by at least one record (no orphan procedure);
4. every path the method documents, the Skills, ARCHITECTURE.md and the starting guide cite exists
   in the tree (paths with <placeholders> or * are patterns and are skipped). Top-level documents
   and trees that a copied project does not carry are skipped, so the check runs unchanged on a
   copy of the tree.

    python tools/check_traceability.py              # check; prints "traceability complete" or the gaps
    python tools/check_traceability.py --manifest   # also regenerate governance/MANIFEST.md

When migrating the factory to another project, run it after replacing placeholders with real
records: a record moved or renamed without its links fails here.
"""
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ / "governance" / "skills"
CAMPOS = ["record", "path", "what", "subsystem", "pattern", "confidential", "built-with", "created-by",
          "changed-by", "reviewed-by", "read-by", "owns", "references", "size"]
ROLES = ["built-with", "created-by", "changed-by", "reviewed-by", "read-by"]
SECCIONES = ["## Purpose", "## What it accomplishes", "## How to build it", "## What it looks like",
             "## How it is checked"]
PREFIJOS = ("create-", "modify-", "review-", "update-", "build-", "run-", "log-", "stand-",
            "verify-", "generate-")
ARBOLES = ["governance", "product", "communications", "data", "research"]


def registros():
    for arbol in ARBOLES:
        if not (RAIZ / arbol).is_dir():
            continue
        for f in sorted((RAIZ / arbol).rglob("*")):
            if f.is_file() and f.suffix in (".md", ".py"):
                m = re.search(r"```factory-record\n(.*?)\n```", f.read_text(), re.S)
                if m:
                    campos = dict(l.split(": ", 1) for l in m.group(1).splitlines() if ": " in l)
                    yield f, campos


def skills_de(valor):
    """Skill names in a field: the first word of each comma-separated item, when it looks like one."""
    nombres = []
    for item in re.split(r",\s*", valor):
        for palabra in re.findall(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)+", item):
            if palabra.startswith(PREFIJOS):
                nombres.append(palabra)
    return nombres


def main():
    problemas = []
    existentes = {p.parent.name for p in SKILLS.glob("*/SKILL.md")}
    usados = {}
    filas = []
    for f, c in registros():
        rel = f.relative_to(RAIZ).as_posix()
        for k in CAMPOS:
            if k not in c:
                problemas.append(f"{rel}: missing field '{k}'")
        if "— placeholder" in f.read_text().splitlines()[0]:
            texto = f.read_text()
            for sec in SECCIONES:
                if sec not in texto:
                    problemas.append(f"{rel}: placeholder without section '{sec}'")
        if c.get("path") != rel:
            problemas.append(f"{rel}: path field says '{c.get('path')}'")
        for rol in ROLES:
            for s in skills_de(c.get(rol, "")):
                if s not in existentes:
                    problemas.append(f"{rel}: {rol} names a Skill that does not exist: '{s}'")
                usados.setdefault(s, set()).add((rol, rel))
        filas.append((rel, c))

    for s in sorted(existentes - set(usados)):
        problemas.append(f"Skill no record names: {s}")

    raiz_docs = [RAIZ / n for n in ("ARCHITECTURE.md", "HOW-TO-CAPITALIZE.md", "CLAUDE.md") if (RAIZ / n).is_file()]
    citas = [*raiz_docs, *(RAIZ / "governance").glob("*.md"), *SKILLS.glob("*/SKILL.md")]
    for f in citas:
        for n, linea in enumerate(f.read_text().splitlines(), 1):
            for ruta in re.findall(r"\b(?:governance|product|communications|data|research)/[A-Za-z0-9_./<>*-]+", linea):
                ruta = ruta.rstrip(".,):`")
                if "<" in ruta or "*" in ruta:
                    continue
                if not (RAIZ / ruta).exists():
                    problemas.append(f"{f.relative_to(RAIZ)}:{n}: cites '{ruta}', which does not exist")

    if "--manifest" in sys.argv:
        escribir_manifiesto(filas, existentes, usados)

    print("\n".join(problemas) if problemas else
          f"traceability complete: {len(filas)} records, {len(existentes)} Skills, every Skill named, every cited path present")
    return 1 if problemas else 0


def escribir_manifiesto(filas, existentes, usados):
    corto = lambda v: v.replace("|", "/")
    out = ["# Manifest — the factory's records and their Skills", "",
           "```", "provenance:",
           "  derived from: the factory-record block at the top of every record in governance/, product/, communications/, data/, research/",
           "  regenerate:   python tools/check_traceability.py --manifest",
           "  do not edit by hand", "```", "",
           "## Records", "",
           "| Record | Path | Subsystem | Built with | Created by | Changed by | Reviewed by |",
           "|---|---|---|---|---|---|---|"]
    for rel, c in sorted(filas, key=lambda x: x[0]):
        out.append(f"| {corto(c['record'])} | `{rel}` | {corto(c['subsystem'])} | {corto(c['built-with'])} | "
                   f"{corto(c['created-by'])} | {corto(c['changed-by'])} | {corto(c['reviewed-by'])} |")
    out += ["", "## Skills → records", "",
            "| Skill | Creates | Changes | Reviews | Reads |", "|---|---|---|---|---|"]
    for s in sorted(existentes):
        celdas = []
        for rol in ROLES[1:]:
            rs = sorted(r for (ro, r) in usados.get(s, ()) if ro == rol)
            celdas.append("<br>".join(f"`{r}`" for r in rs) or "—")
        out.append(f"| `{s}` | " + " | ".join(celdas) + " |")
    (RAIZ / "governance" / "MANIFEST.md").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    sys.exit(main())
