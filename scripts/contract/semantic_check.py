#!/usr/bin/env python3
"""Semantic checks for Skill manifests and execution reports that JSON Schema cannot express (contract 0.1.1-draft).

Run it after JSON Schema validation against contract/manifest.schema.json or contract/execution-report.schema.json;
it does not repeat the schema's checks, and it never raises on a document the schema would reject.

  manifest  duplicate capability_id: one capability declared more than once (CT-004; no silent overwrite)
  report    empty version range: a CLEARED proposal whose ">=A <B" selector has A not strictly below B
            (contract section 2.3; CT-029: such a proposal is DECLINED with SKILL_RESULT_MALFORMED)

Usage: semantic_check.py {manifest|report} FILE...
Exit 0 when every file passes, 1 when any problem is found (one "FILE: PATH: message" line each),
2 on usage errors or a file that cannot be read as JSON. Standard library only.
"""
import json
import re
import sys

SEMVER = r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
RANGE = re.compile(rf"^>={SEMVER} <{SEMVER}$")


def version_range_is_empty(selector):
    """True for a ">=A <B" range with A >= B (numeric SemVer order); False for any other selector."""
    m = RANGE.match(selector) if isinstance(selector, str) else None
    if not m:
        return False
    numbers = [int(x) for x in m.groups()]
    return tuple(numbers[:3]) >= tuple(numbers[3:])


def manifest_problems(doc):
    out = []
    capabilities = doc.get("capabilities") if isinstance(doc, dict) else None
    if not isinstance(capabilities, list):
        return out
    first = {}
    for index, cap in enumerate(capabilities):
        cid = cap.get("capability_id") if isinstance(cap, dict) else None
        if not isinstance(cid, str):
            continue
        if cid in first:
            out.append(f"$.capabilities[{index}]: duplicate capability_id {cid!r} (first declared at "
                       f"$.capabilities[{first[cid]}]); declare each capability once (CT-004)")
        else:
            first[cid] = index
    return out


def report_problems(doc):
    out = []
    if not isinstance(doc, dict):
        return out
    selector = doc.get("requested_version_constraint")
    if doc.get("disposition") == "CLEARED" and version_range_is_empty(selector):
        out.append(f"$.requested_version_constraint: empty version range {selector!r} on a CLEARED proposal; the lower "
                   "bound must be strictly below the upper bound, else the proposal is DECLINED with "
                   "SKILL_RESULT_MALFORMED (contract 2.3, CT-029)")
    return out


CHECKS = {"manifest": manifest_problems, "report": report_problems}


def problems(kind, doc):
    """Semantic problems of one parsed document of the given kind ('manifest' or 'report')."""
    return CHECKS[kind](doc)


def main(argv):
    if len(argv) < 2 or argv[0] not in CHECKS:
        print(__doc__.strip().splitlines()[-4], file=sys.stderr)
        return 2
    kind, found = argv[0], 0
    for path in argv[1:]:
        try:
            with open(path, encoding="utf-8") as handle:
                doc = json.load(handle)
        except (OSError, ValueError) as exc:
            print(f"{path}: cannot read JSON: {exc}", file=sys.stderr)
            return 2
        for problem in problems(kind, doc):
            print(f"{path}: {problem}")
            found += 1
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
