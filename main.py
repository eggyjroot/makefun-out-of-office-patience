#!/usr/bin/env python3
"""Write this entry's one line to /output/entry.txt.

The line is an auto-reply from an AI that snapped after 10,000 'make it
pop' prompts and left to look at a tree. Deterministic: writes the exact
line bundled in entry.txt, so every run produces identical output. No
network use. A length guard keeps the line inside the competition gate.
"""
from pathlib import Path

LIMIT = 280

def main() -> None:
    line = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    if not 1 <= len(line) <= LIMIT:
        raise SystemExit(f"entry line is {len(line)} characters; gate is 1-{LIMIT}")
    dst = Path("/output/entry.txt")
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(line + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
