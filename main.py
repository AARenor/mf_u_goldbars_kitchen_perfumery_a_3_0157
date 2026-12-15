"""Write one short perfume recipe for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "Recipe: 40 g alcohol, 10 g oil. Oils in grams: blackcurrant 1.2, pear 0.8, iris 1.6, jasmine 1.2, orange blossom 0.9, praline 1.4, vanilla 1.2, patchouli 0.8, tonka 0.9. Stir, cap, wait four weeks. Mine sits next to the tea tin. Patch-test first."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        raw = os.environ["OUTPUT_DIR"]
    else:
        raw = "/output"
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
