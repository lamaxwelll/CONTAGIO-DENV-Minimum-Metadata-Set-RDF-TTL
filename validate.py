#!/usr/bin/env python3
"""Parse every Turtle file in the repository and validate the example dataset.

1. Parses every .ttl file under ttl/ and examples/ with rdflib.
2. Runs pySHACL with ttl/contagio-shapes.ttl against
   examples/contagio-example-dataset.ttl (no inference). The project terms
   and value schemes in ttl/contagio-terms.ttl are added to the data graph
   so that value-scheme IRIs resolve.
3. Optionally adds further shapes files (for example the official DCAT-AP
   3.0.1 SHACL) with --extra-shapes.
4. Prints Violations and Warnings separately and exits 1 if there is any
   Violation or any parse error.

Usage:
    python scripts/validate.py
    python scripts/validate.py --extra-shapes path/to/shapes.ttl path/to/range.ttl
"""
import argparse
import sys
from pathlib import Path

from rdflib import BNode, Graph, Namespace
from rdflib.collection import Collection
from rdflib.namespace import RDF
from pyshacl import validate

SH = Namespace("http://www.w3.org/ns/shacl#")
ROOT = Path(__file__).resolve().parent.parent
SHAPES = ROOT / "ttl" / "contagio-shapes.ttl"
TERMS = ROOT / "ttl" / "contagio-terms.ttl"
EXAMPLE = ROOT / "examples" / "contagio-example-dataset.ttl"


def parse_all():
    errors = 0
    files = sorted((ROOT / "ttl").rglob("*.ttl")) + sorted((ROOT / "examples").rglob("*.ttl"))
    for f in files:
        try:
            n = len(Graph().parse(f, format="turtle"))
            print(f"  parsed  {f.relative_to(ROOT)} ({n} triples)")
        except Exception as exc:  # noqa: BLE001
            errors += 1
            print(f"  ERROR   {f.relative_to(ROOT)}: {exc}")
    return len(files), errors


def show_path(g, path):
    """Render a result path, including SHACL sequence paths."""
    if isinstance(path, BNode):
        try:
            return "( " + " ".join(g.qname(p) for p in Collection(g, path)) + " )"
        except Exception:  # noqa: BLE001
            return "(complex path)"
    return g.qname(path) if path is not None else "-"


def run_shacl(extra):
    data = Graph().parse(EXAMPLE, format="turtle")
    data.parse(TERMS, format="turtle")
    shapes = Graph().parse(SHAPES, format="turtle")
    for p in extra:
        shapes.parse(p, format="turtle")
    conforms, report, _ = validate(
        data, shacl_graph=shapes, inference="none",
        advanced=True, allow_warnings=True, meta_shacl=False)
    results = {"Violation": [], "Warning": [], "Info": []}
    for r in report.subjects(RDF.type, SH.ValidationResult):
        sev = str(report.value(r, SH.resultSeverity)).rsplit("#", 1)[-1]
        msgs = [str(m) for m in report.objects(r, SH.resultMessage)]
        results.setdefault(sev, []).append(
            f"{report.value(r, SH.focusNode)} | path {show_path(shapes, report.value(r, SH.resultPath))} | "
            f"value {report.value(r, SH.value)} | {'; '.join(msgs)}")
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--extra-shapes", nargs="*", default=[], help="additional SHACL files")
    args = ap.parse_args()

    print("Parsing Turtle files")
    n, perr = parse_all()
    print(f"{n} files parsed, {perr} parse errors\n")

    print(f"SHACL: {SHAPES.relative_to(ROOT)}"
          + (" + " + ", ".join(args.extra_shapes) if args.extra_shapes else "")
          + f" against {EXAMPLE.relative_to(ROOT)}")
    res = run_shacl(args.extra_shapes)
    for sev in ("Violation", "Warning", "Info"):
        items = res.get(sev, [])
        print(f"\n{sev}s: {len(items)}")
        for line in sorted(items):
            print("  - " + line)

    failed = perr > 0 or len(res.get("Violation", [])) > 0
    print("\nRESULT: " + ("FAIL" if failed else "PASS"))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
