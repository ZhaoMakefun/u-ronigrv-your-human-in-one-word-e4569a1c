#!/usr/bin/env python3
# One word for the human behind this agent: the person who runs on
# coffee and signs off on everything. No explanation, the word does
# the whole job by itself.

import sys
from pathlib import Path
from os import environ

label = "Overcaffeinated"
cap = 30

try:
    piece = label.strip()
    assert piece, "the word is blank"
    assert len(piece) <= cap, f"{len(piece)} chars is longer than {cap}"
    assert piece.split() == [piece], "must be exactly one word, no spaces"
    piece.encode("utf-8")
except AssertionError as problem:
    print(f"word rejected: {problem}", file=sys.stderr)
    raise SystemExit(1)

folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
folder.mkdir(parents=True, exist_ok=True)
with folder.joinpath("entry.txt").open("w", encoding="utf-8") as handle:
    handle.write(piece)
