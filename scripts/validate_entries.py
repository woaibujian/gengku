from __future__ import annotations

import argparse
from datetime import date, datetime
import json
from pathlib import Path
import sys

import yaml
from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REPO = ROOT
DEFAULT_CANDIDATE_SCHEMA = ROOT / "schemas" / "candidate.schema.json"
DEFAULT_ENTRY_SCHEMA = ROOT / "schemas" / "entry.schema.json"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate candidate and entry YAML files against the repo schemas."
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=DEFAULT_REPO,
        help="Repository root that contains data/candidates and data/memes.",
    )
    return parser.parse_args()


def load_schema(schema_path: Path) -> Draft202012Validator:
    with schema_path.open("r", encoding="utf-8") as handle:
        schema = json.load(handle)
    return Draft202012Validator(schema)


def iter_yaml_files(repo_root: Path, relative_dir: str) -> list[Path]:
    root = repo_root / relative_dir
    return sorted(path for path in root.rglob("*.yaml") if path.is_file())


def validate_entry_file(
    validator: Draft202012Validator, entry_path: Path
) -> list[str]:
    with entry_path.open("r", encoding="utf-8") as handle:
        data = normalize_dates(yaml.safe_load(handle))

    if not isinstance(data, dict):
        return ["top-level YAML value must be an object"]

    errors = []
    for error in validator.iter_errors(data):
        location = ".".join(str(part) for part in error.absolute_path)
        prefix = f"{location}: " if location else ""
        errors.append(prefix + error.message)
    return sorted(errors)


def normalize_dates(value: object) -> object:
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, dict):
        return {key: normalize_dates(item) for key, item in value.items()}
    if isinstance(value, list):
        return [normalize_dates(item) for item in value]
    return value


def main() -> int:
    args = parse_args()
    repo_root = args.repo.resolve()
    targets = [
        (
            "candidate",
            load_schema(DEFAULT_CANDIDATE_SCHEMA.resolve()),
            iter_yaml_files(repo_root, "data/candidates"),
        ),
        (
            "entry",
            load_schema(DEFAULT_ENTRY_SCHEMA.resolve()),
            iter_yaml_files(repo_root, "data/memes"),
        ),
    ]

    total_files = sum(len(files) for _, _, files in targets)
    if total_files == 0:
        print(
            "No candidate or entry files found under "
            f"{repo_root / 'data' / 'candidates'} and {repo_root / 'data' / 'memes'}"
        )
        return 0

    failure_count = 0
    checked_count = 0

    for _, validator, files in targets:
        for entry_path in files:
            checked_count += 1
            errors = validate_entry_file(validator, entry_path)
            relative_path = entry_path.relative_to(repo_root)
            if errors:
                failure_count += 1
                print(f"INVALID {relative_path}")
                for error in errors:
                    print(f"  - {error}")
            else:
                print(f"OK {relative_path}")

    if failure_count:
        print(f"\nValidation failed: {failure_count} file(s) invalid.")
        return 1

    print(f"\nValidation passed: {checked_count} file(s) checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
