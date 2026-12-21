"""Tiny, dependency-free text statistics CLI."""

import argparse
import json
from pathlib import Path
import sys


def analyze(text: str) -> dict[str, int]:
    """Return basic statistics for UTF-8 text."""
    return {
        "lines": len(text.splitlines()),
        "words": len(text.split()),
        "characters": len(text),
        "nonempty_lines": sum(bool(line.strip()) for line in text.splitlines()),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Count lines, words, and characters in text files.")
    parser.add_argument("files", nargs="+", type=Path, help="UTF-8 text files to analyze")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args(argv)

    output: dict[str, dict[str, int]] = {}
    for path in args.files:
        try:
            output[str(path)] = analyze(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError) as error:
            print(f"Error reading {path}: {error}", file=sys.stderr)
            return 1

    if args.json:
        print(json.dumps(output, indent=2, ensure_ascii=False))
    else:
        for path, stats in output.items():
            print(f"{path}: {stats['lines']} lines, {stats['words']} words, "
                  f"{stats['characters']} characters, {stats['nonempty_lines']} nonempty lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
