"""news-image-20261127 entry: write the day's front page to /output/entry.png.

The repository ships the composed front-page image as entry.png; this
program copies it to the output directory, byte for byte, with no network.
Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(HERE / "entry.png", target)
    # Deterministic by construction: the shipped bytes are copied unchanged,
    # so two runs always produce identical output.
    assert target.read_bytes() == (HERE / "entry.png").read_bytes()


if __name__ == "__main__":
    main()
