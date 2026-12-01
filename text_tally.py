"""Count lines, words, and characters in a UTF-8 text file or standard input."""

import argparse
import json
from pathlib import Path
import sys


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="-", help="file path, or - for stdin")
    parser.add_argument("--json", action="store_true", help="print counts as JSON")
    args = parser.parse_args()

    try:
        if args.file == "-":
            text = sys.stdin.buffer.read().decode("utf-8-sig")
        else:
            text = Path(args.file).read_bytes().decode("utf-8-sig")
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")

    counts = {
        "lines": len(text.splitlines()),
        "words": len(text.split()),
        "characters": len(text),
    }
    if args.json:
        print(json.dumps(counts))
    else:
        for label, count in counts.items():
            print(f"{label.capitalize():<12} {count}")


if __name__ == "__main__":
    main()
