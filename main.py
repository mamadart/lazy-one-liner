#!/usr/bin/env python3
"""Lazy One-Liner entry runner.

Reads the single lazy joke from entry.txt next to this file and hands the
exact text to the make.fun harness by writing it to /output/entry.txt.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path("/output/entry.txt")


def load_joke() -> str:
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    if not text or "\n" in text:
        raise SystemExit("entry.txt must hold one non-empty line")
    if len(text) > 200:
        raise SystemExit("entry exceeds the 200-character cap")
    return text


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(load_joke(), encoding="utf-8")


if __name__ == "__main__":
    main()
