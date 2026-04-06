from __future__ import annotations

import json
from pathlib import Path
import unittest

import yaml
from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "candidate.schema.json"
FIXTURES = ROOT / "tests" / "fixtures" / "candidate-schema"


class CandidateSchemaTests(unittest.TestCase):
    def load_validator(self) -> Draft202012Validator:
        with SCHEMA_PATH.open("r", encoding="utf-8") as handle:
            schema = json.load(handle)
        return Draft202012Validator(schema)

    def load_yaml(self, filename: str) -> object:
        with (FIXTURES / filename).open("r", encoding="utf-8") as handle:
            return yaml.safe_load(handle)

    def test_valid_candidate_passes(self) -> None:
        validator = self.load_validator()
        data = self.load_yaml("valid-candidate.yaml")
        errors = sorted(validator.iter_errors(data), key=lambda err: list(err.absolute_path))
        self.assertEqual(errors, [])

    def test_invalid_candidate_fails(self) -> None:
        validator = self.load_validator()
        data = self.load_yaml("invalid-candidate.yaml")
        errors = list(validator.iter_errors(data))
        self.assertTrue(errors)
        messages = "\n".join(error.message for error in errors)
        self.assertIn("source_urls", messages)


if __name__ == "__main__":
    unittest.main()
