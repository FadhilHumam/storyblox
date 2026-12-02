"""Count a plain UTF-8 VO, including spaces and newline characters."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="Plain VO text without writing-block fences")
    parser.add_argument("--max-chars", type=int, default=1499)
    args = parser.parse_args()
    if args.max_chars < 1:
        parser.error("--max-chars must be positive")
    try:
        with args.file.open("r", encoding="utf-8-sig", newline="") as source:
            text = source.read()
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    result = {
        "characters_including_whitespace": len(text),
        "words": len(text.split()),
        "max_characters": args.max_chars,
        "within_limit": len(text) <= args.max_chars,
        "note": "Counts Unicode code points. Counts every CR and LF. Does not measure audio duration or judge story logic.",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["within_limit"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
