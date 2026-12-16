#!/usr/bin/env python3
"""Contract tests: the JSON Schemas under contract/ against the fixtures under tests/contract/fixtures/.

Each fixture is listed in fixtures/cases.json with the result it must get. A 'valid' fixture must pass; an 'invalid'
fixture must be rejected, with a message that names what makes it invalid. Test-only dependency: jsonschema
(Draft 2020-12). It is not a runtime dependency of anything in this repository.
"""
import json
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


def load(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def validator(kind):
    return Draft202012Validator(load(SCHEMAS[kind]))


def schema_errors(kind, instance):
    """Messages for every schema error, each prefixed with the JSON path of the failing value."""
    return [f"{e.json_path}: {e.message}" for e in validator(kind).iter_errors(instance)]


def cases():
    return load(FIXTURES / "cases.json")["cases"]


class SchemaFiles(unittest.TestCase):
    def test_schemas_are_valid_draft_2020_12(self):
        for kind, path in SCHEMAS.items():
            with self.subTest(schema=path.name):
                Draft202012Validator.check_schema(load(path))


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
                self.assertEqual(schema_errors(case["schema"], load(FIXTURES / case["file"])), [])

    def test_invalid_fixtures_are_rejected_for_the_stated_reason(self):
        for case in cases():
            if case["expect"] != "invalid":
                continue
            with self.subTest(fixture=case["file"]):
                errors = schema_errors(case["schema"], load(FIXTURES / case["file"]))
                self.assertTrue(errors, "fixture was accepted")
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


if __name__ == "__main__":
    unittest.main()
