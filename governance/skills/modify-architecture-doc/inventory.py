"""
Assumes a Django-style layout (product/apps/<module>/models.py,
management/commands/). Adapt the four collectors to another stack.

Inventory of the built system, set against architecture.md.

Prints what the code holds — modules, tables, commands, cross-module calls,
architecture tests — and, for each, whether architecture.md names it. A name
the document does not mention is a candidate gap, not proof of one: the author
decides, and says so in the "Changed since" section.

Static (reads source, imports nothing), so it needs no database or settings:

    python3 governance/skills/modify-architecture-doc/inventory.py

Exit status 1 when anything is unnamed, so it can gate a commit if wanted.
"""

import ast
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parents[3]
APPS = RAIZ / "product" / "apps"
DOC = RAIZ / "governance" / "architecture" / "architecture.md"
ARQ_TESTS = "test_architecture.py"   # the file holding the ARQ-nn architecture tests


def _modulos():
    return sorted(
        p.name for p in APPS.iterdir()
        if p.is_dir() and not p.name.startswith(("_", ".")) and p.name != "tests"
        and any(p.glob("*.py"))
    )


def _es_modelo(clase):
    for b in clase.bases:
        nombre = b.attr if isinstance(b, ast.Attribute) else getattr(b, "id", "")
        if nombre == "Model":
            return True
    return False


def _tablas(modulo):
    f = APPS / modulo / "models.py"
    if not f.exists():
        return []
    arbol = ast.parse(f.read_text(encoding="utf-8"))
    return [n.name for n in arbol.body if isinstance(n, ast.ClassDef) and _es_modelo(n)]


def _comandos(modulo):
    d = APPS / modulo / "management" / "commands"
    return sorted(p.stem for p in d.glob("*.py") if not p.stem.startswith("_")) if d.exists() else []


def _llamadas(modulo, comandos=False):
    """Other modules this one imports: its own code, or (comandos=True) its
    management commands, which are entry points rather than module code.
    Tests, migrations and admin are excluded."""
    destinos = set()
    for f in (APPS / modulo).rglob("*.py"):
        partes = set(f.relative_to(APPS).parts)
        if {"tests", "migrations"} & partes or f.name == "admin.py":
            continue
        if ("management" in partes) != comandos:
            continue
        for n in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
            if isinstance(n, ast.ImportFrom) and n.module and n.module.startswith("apps."):
                otro = n.module.split(".")[1]
                if otro != modulo:
                    destinos.add(otro)
    return sorted(destinos)


def _pruebas_arq():
    f = APPS / "tests" / ARQ_TESTS
    return sorted(set(re.findall(r"def test_(arq_\d+)", f.read_text(encoding="utf-8"))))


def main():
    doc = DOC.read_text(encoding="utf-8")
    sin_nombrar = []

    def marca(nombre, patron=None):
        ok = re.search(patron or rf"\b{re.escape(nombre)}\b", doc, re.IGNORECASE)
        if not ok:
            sin_nombrar.append(nombre)
        return "  " if ok else "!!"

    print(f"Inventory of {APPS.relative_to(RAIZ)} against {DOC.relative_to(RAIZ)}")
    print("'!!' = not named anywhere in the document\n")
    for m in _modulos():
        patron = rf"apps/{m}\b|`{m}`|\b{m}\.services"
        print(f"{marca(m, patron)} module {m}")
        for t in _tablas(m):
            print(f"{marca(t)}   table   {t}")
        for c in _comandos(m):
            print(f"{marca(c)}   command {c}")
        for etiqueta, llamadas in (("calls", _llamadas(m)), ("cmds call", _llamadas(m, True))):
            if llamadas:
                print(f"     {etiqueta:9} {', '.join(llamadas)}")
    print()
    for a in _pruebas_arq():
        etiqueta = a.upper().replace("_", "-")
        print(f"{marca(etiqueta)} test    {etiqueta}")

    print(f"\n{len(sin_nombrar)} unnamed: {', '.join(sin_nombrar) or 'none'}")
    return 1 if sin_nombrar else 0


if __name__ == "__main__":
    sys.exit(main())
