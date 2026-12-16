#!/usr/bin/env python3
"""List the conformance cases CT-001..CT-035 and which of them the contract fixtures exercise.

Reads the test matrix of contract/CONFORMANCE_TEST_PLAN.md and the 'refs' of tests/contract/fixtures/cases.json, and
prints a Markdown table: each CT case, its test class from the plan, and either the fixtures that exercise it or
"not yet executable here (no fixture)". A fixture exercises the schema or semantic part of a case only; behaviour that needs a runtime
or an upstream interface is not executed by any fixture. Exit 1 when cases.json names a CT ID the plan does not have.
Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "contract" / "CONFORMANCE_TEST_PLAN.md"
CASES = Path(__file__).resolve().parent / "fixtures" / "cases.json"
ROW = re.compile(r"^\|\s*(CT-\d{3})\s*\|([^|]*)\|([^|]*)\|([^|]*)\|([^|]*)\|\s*$")
CT = re.compile(r"\bCT-\d{3}\b")


def plan_cases(text):
    """{CT id: test class} from the plan's test matrix, in plan order."""
    out = {}
    for line in text.splitlines():
        m = ROW.match(line)
        if m:
            out[m.group(1)] = m.group(5).strip()
    return out


def fixture_refs(cases):
    """{CT id: [fixture files]} from the refs of cases.json."""
    out = {}
    for case in cases:
        for ref in case.get("refs", []):
            for ct in CT.findall(ref):
                out.setdefault(ct, []).append(f"{case['file']} ({case['expect']})")
    return out


def main():
    plan = plan_cases(PLAN.read_text(encoding="utf-8"))
    refs = fixture_refs(json.loads(CASES.read_text(encoding="utf-8"))["cases"])
    unknown = sorted(set(refs) - set(plan))
    covered = [ct for ct in plan if ct in refs]
    print("## Conformance cases and contract fixtures\n")
    print(f"{len(covered)} of {len(plan)} CT cases have fixtures (schema or semantic part only); "
          f"{len(plan) - len(covered)} are not yet executable here (no fixture).\n")
    print("| Case | Test class (plan) | Status |")
    print("|---|---|---|")
    for ct, test_class in plan.items():
        status = ("fixtures: " + "; ".join(refs[ct])) if ct in refs else "not yet executable here (no fixture)"
        print(f"| {ct} | {test_class} | {status} |")
    if unknown:
        print(f"\ncases.json names CT IDs that are not in the plan: {', '.join(unknown)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
