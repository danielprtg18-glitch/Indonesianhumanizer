"""Command line interface."""
import argparse
import json
import sys
from pathlib import Path
from . import humanize

def main():
    parser = argparse.ArgumentParser(description="Conservative Indonesian prose editor")
    parser.add_argument("file", type=Path, help="UTF-8 input file")
    parser.add_argument("--report", action="store_true", help="Print edits as JSON on stderr")
    args = parser.parse_args()
    try:
        original = args.file.read_text(encoding="utf-8")
        edited, changes = humanize(original)
        sys.stdout.write(edited)
        if args.report:
            print(json.dumps({"change_count": len(changes), "changes": changes}, ensure_ascii=False), file=sys.stderr)
    except (OSError, UnicodeError) as exc:
        parser.exit(2, f"error: {exc}\n")

if __name__ == "__main__":
    main()
