#!/usr/bin/env python3
"""
validate_vocab.py — TOEIC Vocabulary CSV Schema & Quality Validator
Ensures vocabulary CSV datasets strictly conform to the 8-column schema,
RFC 4180 escaping, taxonomy constraints, and embedded synonyms convention.
"""

import csv
import sys
import os
import re
from pathlib import Path

EXPECTED_HEADER = [
    "word",
    "phonetic",
    "translation_vi",
    "explanation",
    "example",
    "example_vi",
    "type",
    "group_name",
]

ALLOWED_TYPES = {
    "noun",
    "verb",
    "adjective",
    "adverb",
    "preposition",
    "pronoun",
    "conjunction",
    "determiner",
    "interjection",
    "phrasal verb",
    "idiom",
    "phrase",
    "collocation",
    "modal verb",
}

GROUP_NAME_PATTERN = re.compile(r"^(?:(Listening|Reading) - Lesson \d+|(?:Study4 - )?List \d+)$")
SYNONYMS_PATTERN = re.compile(r"\(Syn:\s*[^)]+\)")


def validate_file(file_path: Path) -> tuple[int, int, list[str]]:
    """
    Validates a single vocabulary CSV file.
    Returns: (error_count, warning_count, messages)
    """
    errors = []
    warnings = []

    if not file_path.is_file():
        return 1, 0, [f"ERROR: File not found: {file_path}"]

    try:
        with open(file_path, mode="r", encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f)
            rows = list(reader)
    except Exception as e:
        return 1, 0, [f"ERROR: Failed to read file {file_path}: {e}"]

    if not rows:
        return 1, 0, [f"ERROR: File {file_path} is completely empty."]

    # 1. Header Validation
    header = rows[0]
    if header != EXPECTED_HEADER:
        errors.append(
            f"Line 1 (Header mismatch):\n"
            f"  Expected: {EXPECTED_HEADER}\n"
            f"  Actual:   {header}"
        )

    # 2. Data Rows Validation
    total_data_rows = len(rows) - 1
    if total_data_rows == 0:
        errors.append("ERROR: File has header but no data rows.")

    for idx, row in enumerate(rows[1:], start=2):
        # Column count check
        if len(row) != len(EXPECTED_HEADER):
            errors.append(
                f"Line {idx}: Expected {len(EXPECTED_HEADER)} columns, but found {len(row)}. Raw: {row}"
            )
            continue

        word, phonetic, trans_vi, explanation, example, example_vi, pos_type, group_name = row

        # Non-empty checks
        if not word.strip():
            errors.append(f"Line {idx}: 'word' is empty.")
        if not phonetic.strip():
            errors.append(f"Line {idx}: 'phonetic' is empty for word '{word}'.")
        if not trans_vi.strip():
            errors.append(f"Line {idx}: 'translation_vi' is empty for word '{word}'.")
        if not explanation.strip():
            errors.append(f"Line {idx}: 'explanation' is empty for word '{word}'.")
        if not example.strip():
            errors.append(f"Line {idx}: 'example' is empty for word '{word}'.")
        if not example_vi.strip():
            errors.append(f"Line {idx}: 'example_vi' is empty for word '{word}'.")

        # Type taxonomy check
        if pos_type not in ALLOWED_TYPES:
            errors.append(
                f"Line {idx}: Invalid type '{pos_type}' for word '{word}'. Must be one of {sorted(ALLOWED_TYPES)}"
            )

        # Group name check
        if not GROUP_NAME_PATTERN.match(group_name.strip()):
            warnings.append(
                f"Line {idx}: 'group_name' ('{group_name}') does not follow standard pattern '<Listening|Reading> - Lesson XX' or 'List XX'"
            )

        # Synonyms check (Warning)
        if not SYNONYMS_PATTERN.search(explanation):
            warnings.append(
                f"Line {idx}: Word '{word}' lacks embedded synonyms in explanation. Expected format '(Syn: ...)'"
            )

    messages = [f"  [!] {e}" for e in errors] + [f"  [*] {w}" for w in warnings]
    return len(errors), len(warnings), messages


def main():
    if len(sys.argv) < 2:
        print("Usage: python validate_vocab.py <path_to_csv_file_or_directory> [...]")
        sys.exit(1)

    target_paths = []
    for arg in sys.argv[1:]:
        p = Path(arg)
        if p.is_dir():
            target_paths.extend(sorted(p.glob("*.csv")))
        elif p.is_file():
            target_paths.append(p)
        else:
            print(f"Warning: Path not found: {arg}")

    if not target_paths:
        print("No CSV files found to validate.")
        sys.exit(1)

    print("=" * 70)
    print(f"TOEIC Vocabulary Quality Validation ({len(target_paths)} files)")
    print("=" * 70)

    total_errors = 0
    total_warnings = 0

    for path in target_paths:
        err_count, warn_count, msgs = validate_file(path)
        total_errors += err_count
        total_warnings += warn_count

        status = "PASSED" if err_count == 0 else "FAILED"
        warn_text = f" ({warn_count} warnings)" if warn_count > 0 else ""
        print(f"[{status}] {path.name}{warn_text}")

        for m in msgs:
            print(m)

    print("-" * 70)
    print(f"Summary: {len(target_paths)} files checked | Total Errors: {total_errors} | Total Warnings: {total_warnings}")
    print("=" * 70)

    if total_errors > 0:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
