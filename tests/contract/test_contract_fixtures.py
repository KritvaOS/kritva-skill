#!/usr/bin/env python3
"""Contract tests: the JSON Schemas under contract/ and the semantic check against the fixtures under tests/contract/fixtures/.

Each fixture is listed in fixtures/cases.json with the result it must get. A 'valid' fixture must pass the schema and
the semantic check; an 'invalid' fixture must be rejected by the layer named in its case, with a message that names
what makes it invalid. Test-only dependency: jsonschema (Draft 2020-12). The semantic check uses the standard library.
"""
import importlib.util
import json
import re
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "contract"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
SCHEMAS = {
    "manifest": CONTRACT / "manifest.schema.json",
    "report": CONTRACT / "execution-report.schema.json",
}
_spec = importlib.util.spec_from_file_location("semantic_check", ROOT / "scripts" / "contract" / "semantic_check.py")
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)


def load(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def validator(kind):
    return Draft202012Validator(load(SCHEMAS[kind]))


def schema_errors(kind, instance):
    """Messages for every schema error, each prefixed with the JSON path of the failing value."""
    return [f"{e.json_path}: {e.message}" for e in validator(kind).iter_errors(instance)]


def semantic_errors(kind, instance):
    return S.problems(kind, instance)


LAYERS = {"schema": schema_errors, "semantic": semantic_errors}


def cases():
    return load(FIXTURES / "cases.json")["cases"]


class SchemaFiles(unittest.TestCase):
    def test_schemas_are_valid_draft_2020_12(self):
        for kind, path in SCHEMAS.items():
            with self.subTest(schema=path.name):
                Draft202012Validator.check_schema(load(path))


class ContractVersion(unittest.TestCase):
    """Each schema accepts only the contract version at the end of its $id (KSTD-CON-001 2.2, PROPOSED)."""

    def test_const_equals_the_version_in_the_id(self):
        for kind, path in SCHEMAS.items():
            with self.subTest(schema=path.name):
                schema = load(path)
                self.assertEqual(schema["properties"]["contract_version"]["const"], schema["$id"].rsplit(":", 1)[1])

    def test_a_document_for_another_version_is_rejected(self):
        for kind, name in (("manifest", "manifest/valid/minimal.json"), ("report", "report/valid/declined.json")):
            for version in ("0.1.0", "0.1.1", "1.0.0", "0.1.1-rc.1"):
                with self.subTest(schema=kind, version=version):
                    doc = load(FIXTURES / name)
                    doc["contract_version"] = version
                    errors = schema_errors(kind, doc)
                    self.assertTrue(any("contract_version" in e for e in errors), errors)

class Fixtures(unittest.TestCase):
    def test_every_fixture_is_listed_once(self):
        listed = [c["file"] for c in cases()]
        on_disk = sorted(p.relative_to(FIXTURES).as_posix() for p in FIXTURES.rglob("*.json") if p.name != "cases.json")
        self.assertEqual(len(listed), len(set(listed)), "a fixture is listed twice in cases.json")
        self.assertEqual(sorted(listed), on_disk)

    def test_valid_fixtures_pass(self):
        for case in cases():
            if case["expect"] != "valid":
                continue
            with self.subTest(fixture=case["file"]):
                doc = load(FIXTURES / case["file"])
                self.assertEqual(schema_errors(case["schema"], doc), [])
                self.assertEqual(semantic_errors(case["schema"], doc), [])

    def test_invalid_fixtures_are_rejected_for_the_stated_reason(self):
        for case in cases():
            if case["expect"] != "invalid":
                continue
            with self.subTest(fixture=case["file"]):
                errors = LAYERS[case["layer"]](case["schema"], load(FIXTURES / case["file"]))
                self.assertTrue(errors, f"the {case['layer']} layer accepted the fixture")
                self.assertTrue(any(case["match"] in e for e in errors), f"no error mentions {case['match']!r}: {errors}")


class ExecutionId(unittest.TestCase):
    """KCI-SKILL-01: contract 7.2.1 rule 1 builds client_request_id from execution_id, so a report must carry it."""

    def setUp(self):
        self.report = load(FIXTURES / "report" / "valid" / "cleared-completed.json")

    def test_execution_id_is_required(self):
        self.assertIn("execution_id", load(SCHEMAS["report"])["$defs"]["execution"]["required"])

    def test_report_without_execution_id_is_rejected(self):
        del self.report["execution"]["execution_id"]
        errors = schema_errors("report", self.report)
        self.assertTrue(any("execution_id" in e for e in errors), errors)

    def test_execution_id_uses_the_shared_identifier_set(self):
        self.report["execution"]["execution_id"] = "bad id/with spaces"
        self.assertTrue(schema_errors("report", self.report))


class ForbiddenStates(unittest.TestCase):
    """KCI-SKILL-02: states the contract forbids (audit Q-CON-05) are rejected by the schema or the semantic check."""

    def setUp(self):
        self.report = load(FIXTURES / "report" / "valid" / "cleared-completed.json")

    def test_only_completed_with_unresolved_is_refused(self):
        for state, status, ok in (("COMPLETED", "UNRESOLVED", False), ("COMPLETED", "NOT_REQUESTED", True),
                                  ("FAILED", "UNRESOLVED", True), ("CANCELLED", "CONFIRMED", True)):
            with self.subTest(state=state, status=status):
                self.report["execution"]["lifecycle_state"] = state
                self.report["execution"]["termination_status"] = status
                self.assertEqual(schema_errors("report", self.report) == [], ok)

    def test_version_range_ordering_is_numeric(self):
        cases = {
            ">=2.0.0 <2.0.0": True, ">=2.0.1 <2.0.0": True, ">=1.10.0 <1.9.0": True, ">=1.9.0 <1.10.0": False,
            ">=0.0.9 <0.1.0": False, "1.2.3": False, "^0.0.3": False, "^1.2.0": False,
        }
        for selector, empty in cases.items():
            with self.subTest(selector=selector):
                self.assertEqual(S.version_range_is_empty(selector), empty)

    def test_semantic_check_tolerates_schema_invalid_input(self):
        for kind, doc in (("manifest", {"capabilities": "x"}), ("manifest", []), ("report", {"disposition": "CLEARED",
                          "requested_version_constraint": 5}), ("report", None)):
            with self.subTest(kind=kind, doc=doc):
                self.assertIsInstance(S.problems(kind, doc), list)

    def test_cli_exit_codes(self):
        import subprocess
        import sys
        script = ROOT / "scripts" / "contract" / "semantic_check.py"
        run = lambda *a: subprocess.run([sys.executable, str(script), *a], capture_output=True, text=True).returncode
        self.assertEqual(run("manifest", str(FIXTURES / "manifest" / "valid" / "minimal.json")), 0)
        self.assertEqual(run("manifest", str(FIXTURES / "manifest" / "invalid" / "duplicate-capability-id.json")), 1)
        self.assertEqual(run("report", str(FIXTURES / "report" / "invalid" / "cleared-empty-version-range.json")), 1)
        self.assertEqual(run("report", str(FIXTURES / "missing.json")), 2)
        self.assertEqual(run("bogus"), 2)


class ContinuousIntegration(unittest.TestCase):
    """KCI-SKILL-03: a CI workflow runs these fixtures, and every CT case is listed with or without fixtures."""

    WORKFLOW = ROOT / ".github" / "workflows" / "contract-tests.yml"

    def test_workflow_runs_the_contract_tests(self):
        self.assertTrue(self.WORKFLOW.is_file(), "missing .github/workflows/contract-tests.yml")
        text = self.WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("python3 -m unittest discover -s tests/contract", text)
        self.assertIn("--require-hashes -r tests/contract/requirements.txt", text)
        self.assertIn("python3 tests/contract/ct_status.py", text)
        self.assertRegex(text, r"(?m)^permissions:\n  contents: read$")
        self.assertRegex(text, r"(?m)^on:\n  pull_request:\n  push:\n    branches: \[main\]$")
        uses = re.findall(r"uses:\s*(\S+)", text)
        self.assertTrue(uses)
        for ref in uses:
            with self.subTest(uses=ref):
                self.assertRegex(ref, r"@[0-9a-f]{40}$", "actions are pinned to a full commit SHA")

    def test_ct_status_lists_every_plan_case(self):
        spec = importlib.util.spec_from_file_location("ct_status", Path(__file__).resolve().parent / "ct_status.py")
        ct = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ct)
        plan = ct.plan_cases((CONTRACT / "CONFORMANCE_TEST_PLAN.md").read_text(encoding="utf-8"))
        self.assertEqual(list(plan), [f"CT-{n:03d}" for n in range(1, 36)])
        refs = ct.fixture_refs(cases())
        self.assertEqual(sorted(set(refs) - set(plan)), [], "cases.json names a CT ID the plan does not have")
        self.assertIn("CT-004", refs)
        self.assertIn("CT-029", refs)


if __name__ == "__main__":
    unittest.main()
