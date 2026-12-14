"""Traceability facts for an eval-suite audit: tests <-> eval-set cases <-> requirements.

Reads the repository only (no test run). First collect the test IDs:

    pytest --collect-only -q > <out-dir>/collected.txt
    python3 traceability.py <repo> <out-dir> [PREFIXES]

PREFIXES is the |-separated list of case-ID prefixes the eval sets use besides EVAL
(default: ARQ). Writes <out-dir>/traceability.json and prints: tests without a
specification row, rows without a test, requirements no specified-and-tested case reaches.
"""
import ast, json, re, sys
from collections import defaultdict
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
PREF = "EVAL|" + (sys.argv[3] if len(sys.argv) > 3 else "ARQ")
ID_RE = re.compile(rf"\b({PREF})-(\d{{1,3}}[a-z]?)\b")
NAME_RE = re.compile(rf"test_({PREF.lower()})_(\d{{1,3}}[a-z]?)(?=_|$)")
REQ_RE = re.compile(r"\bREQ-(\d{3})\b")


def norm(pref, num):
    pref = pref.upper()
    m = re.match(r"(\d+)([a-z]?)", num)
    n, suf = m.group(1), m.group(2)
    return f"{pref}-{int(n):03d}{suf}" if pref == "EVAL" else f"{pref}-{int(n):02d}{suf}"


# ---- tests -----------------------------------------------------------------
collected = [l.strip() for l in (out / "collected.txt").read_text().splitlines() if "::" in l]
per_func = defaultdict(int)
for nodeid in collected:
    path, rest = nodeid.split("::", 1)
    per_func[(path, rest.split("[")[0])] += 1

tests = []
for (path, func), n_cases in sorted(per_func.items()):
    src_path = repo / "product" / path
    src = src_path.read_text()
    lines = src.splitlines()
    tree = ast.parse(src)
    node = next(n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == func)
    doc = ast.get_docstring(node) or ""
    start = min([d.lineno for d in node.decorator_list] + [node.lineno])
    above = []
    i = start - 2
    while i >= 0 and (lines[i].strip().startswith("#") or lines[i].strip() == ""):
        if lines[i].strip().startswith("#"):
            above.insert(0, lines[i].strip())
        i -= 1
    text = " ".join([func, doc] + above)
    ids = {norm(p, n) for p, n in NAME_RE.findall(func)} | {norm(p, n) for p, n in ID_RE.findall(text)}
    tests.append(dict(file=path, func=func, cases=n_cases, line=node.lineno, ids=sorted(ids),
                      reqs=sorted({f"REQ-{r}" for r in REQ_RE.findall(text)}),
                      doc=(doc.splitlines()[0] if doc else "")))

# ---- eval-set specifications ------------------------------------------------
spec = {}
for f in sorted((repo / "governance/evals/eval-sets").glob("*.md")):
    if f.name == "README.md":
        continue
    for ln, line in enumerate(f.read_text().splitlines(), 1):
        if not line.startswith("|"):
            continue
        first = line.split("|")[1].strip().strip("`*~ ")
        m = re.fullmatch(rf"({PREF})-(\d{{1,3}}[a-z]?)", first)
        if m:
            sid = norm(*m.groups())
            spec.setdefault(sid, dict(file=f.name, line=ln, reqs=set()))
            spec[sid]["reqs"] |= {f"REQ-{r}" for r in REQ_RE.findall(line)}

tested = defaultdict(list)
for t in tests:
    for i in t["ids"]:
        tested[i].append(f"{t['file']}::{t['func']}")

unspecified = [t for t in tests if not any(i in spec for i in t["ids"])]
untested = sorted(s for s in spec if s not in tested)

# requirements reached by a specified-and-tested case, vs all requirement IDs
req_doc = (repo / "governance/requirements/requirements.md").read_text()
all_reqs = sorted({f"REQ-{r}" for r in re.findall(r"^\| REQ-(\d{3}) \|", req_doc, re.M)})
reached = set()
for sid, s in spec.items():
    if sid in tested:
        reached |= s["reqs"]
for t in tests:
    reached |= set(t["reqs"])

facts = dict(
    tests_collected=len(collected), test_functions=len(tests), spec_cases=len(spec),
    tests_without_spec=[f"{t['file']}::{t['func']} ({t['cases']} cases) ids={t['ids']}" for t in unspecified],
    spec_without_test=[f"{s} ({spec[s]['file']}:{spec[s]['line']})" for s in untested],
    requirements_total=len(all_reqs), requirements_reached=len(reached & set(all_reqs)),
    requirements_not_reached=sorted(set(all_reqs) - reached),
    per_eval_set={},
)
for f in sorted({s["file"] for s in spec.values()}):
    ids = [s for s in spec if spec[s]["file"] == f]
    facts["per_eval_set"][f] = dict(cases=len(ids), tested=sum(1 for s in ids if s in tested))
(out / "traceability.json").write_text(json.dumps(
    dict(facts=facts, tests=tests, spec={k: dict(v, reqs=sorted(v["reqs"])) for k, v in spec.items()}),
    indent=1, ensure_ascii=False))
print(json.dumps({k: v for k, v in facts.items() if not isinstance(v, list)}, indent=1, ensure_ascii=False))
print("tests without spec:", len(unspecified), "| spec without test:", len(untested),
      "| requirements not reached:", len(facts["requirements_not_reached"]))
