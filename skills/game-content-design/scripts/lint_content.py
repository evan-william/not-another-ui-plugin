"""Check JSONL content records for duplicate mechanics and unclear counterplay."""

import argparse
import json
import sys
from pathlib import Path


def required_text(record, field):
    value = record.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"'{field}' must be a nonempty string")
    return value.strip()


def primitive_ids(value, field, *, allow_empty=True):
    if not isinstance(value, list) or any(not isinstance(item, str) or not item.strip() for item in value):
        raise ValueError(f"'{field}' must be a list of nonempty strings")
    if not allow_empty and not value:
        raise ValueError(f"'{field}' must contain at least one primitive ID")
    return frozenset(item.strip() for item in value)


def read_record(line):
    record = json.loads(line)
    if not isinstance(record, dict):
        raise ValueError("expected a JSON object")

    item_id = required_text(record, "id")
    required_text(record, "family")
    required_text(record, "role")
    trigger = required_text(record, "trigger")
    targeting = required_text(record, "targeting")
    effects = primitive_ids(record.get("effects"), "effects", allow_empty=False)
    blockers = primitive_ids(record.get("blockers"), "blockers")
    counters = primitive_ids(record.get("counters", []), "counters")
    tell = record.get("tell", "")
    if not isinstance(tell, str):
        raise ValueError("'tell' must be a string when present")

    signature = (trigger, targeting, effects, blockers, counters)
    warnings = []
    if not tell.strip():
        warnings.append("missing a readable tell")
    if not counters:
        warnings.append("missing a player counter")
    return item_id, signature, warnings


def lint(path):
    first_id_line = {}
    first_signature = {}
    records = errors = 0
    with path.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            location = f"{path}:{line_number}"
            try:
                item_id, signature, warnings = read_record(line)
            except ValueError as error:
                print(f"{location}: error: {error}", file=sys.stderr)
                errors += 1
                continue

            records += 1
            for warning in warnings:
                print(f"{location}: warning: '{item_id}' {warning}", file=sys.stderr)

            previous_line = first_id_line.setdefault(item_id, line_number)
            if previous_line != line_number:
                print(f"{location}: error: duplicate ID '{item_id}' from line {previous_line}", file=sys.stderr)
                errors += 1

            previous_id, previous_line = first_signature.setdefault(signature, (item_id, line_number))
            if previous_line != line_number:
                print(f"{location}: error: '{item_id}' duplicates the function signature "
                      f"of '{previous_id}' on line {previous_line}", file=sys.stderr)
                errors += 1

    if not records and not errors:
        print(f"{path}: error: no content records", file=sys.stderr)
        return 1
    if errors:
        return 1
    print(f"{path}: {records} content records, {len(first_signature)} distinct function signatures")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="UTF-8 JSONL content file")
    args = parser.parse_args()
    try:
        return lint(args.path)
    except (OSError, UnicodeError) as error:
        print(f"{args.path}: error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
