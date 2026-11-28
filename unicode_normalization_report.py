"""Report text changes under a selected Unicode normalization form."""
from __future__ import annotations

import argparse
import sys
import unicodedata
from pathlib import Path

FORMS = ("NFC", "NFD", "NFKC", "NFKD")


def codepoints(text: str) -> str:
    return " ".join(f"U+{ord(char):04X}" for char in text) or "(empty)"


def compare(text: str, form: str) -> tuple[list[tuple[int, str, str]], str]:
    if form not in FORMS:
        raise ValueError(f"unsupported normalization form: {form}")
    changed: list[tuple[int, str, str]] = []
    normalized_parts = []
    for number, line in enumerate(text.splitlines(keepends=True), 1):
        normalized = unicodedata.normalize(form, line)
        normalized_parts.append(normalized)
        if normalized != line:
            changed.append((number, line, normalized))
    if text and not text.splitlines(keepends=True):
        normalized = unicodedata.normalize(form, text)
        if normalized != text:
            changed.append((1, text, normalized))
            normalized_parts = [normalized]
    return changed, "".join(normalized_parts)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Report Unicode normalization changes without editing the input")
    parser.add_argument("file", type=Path)
    parser.add_argument("--form", choices=FORMS, default="NFC")
    parser.add_argument("--normalized-stdout", action="store_true", help="also print normalized text after the report")
    args = parser.parse_args(argv)
    try:
        text = args.file.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    changed, normalized = compare(text, args.form)
    if changed:
        for number, original, replacement in changed:
            print(f"line {number}: {args.form} changes text")
            print(f"  original: {original.rstrip()} [{codepoints(original.rstrip())}]")
            print(f"  result:   {replacement.rstrip()} [{codepoints(replacement.rstrip())}]")
    else:
        print(f"Normalization check passed: no {args.form} changes.")
    if args.normalized_stdout:
        print("--- normalized text ---")
        sys.stdout.write(normalized)
        if normalized and not normalized.endswith(("\n", "\r")):
            print()
    return 1 if changed else 0


if __name__ == "__main__":
    raise SystemExit(main())
