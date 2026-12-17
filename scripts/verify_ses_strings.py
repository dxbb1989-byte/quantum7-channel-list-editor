#!/usr/bin/env python3
"""Verify that expected names appear in a saved Quantum7 .ses file."""
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) < 3:
        print("usage: verify_ses_strings.py <session.ses> <text1> [text2 ...]")
        return 2
    path = Path(sys.argv[1])
    text = path.read_bytes().decode("utf-8", errors="ignore")
    missing = []
    for value in sys.argv[2:]:
        ok = value in text
        print(f"{'OK  ' if ok else 'MISS'} {value}")
        if not ok:
            missing.append(value)
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
