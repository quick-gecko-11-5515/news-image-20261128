#!/usr/bin/env python3
"""Standard-library entrypoint that exports the rendered front page to MAKEFUN_OUTPUT_DIR."""

from __future__ import annotations

import os
import shutil
from pathlib import Path


def main() -> None:
    repo_dir = Path(__file__).resolve().parent
    src_image = repo_dir / "entry.png"
    if not src_image.is_file():
        raise FileNotFoundError(f"Rendered entry image not found: {src_image}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    dst_image = output_dir / "entry.png"

    if src_image.resolve() != dst_image.resolve():
        shutil.copyfile(src_image, dst_image)


if __name__ == "__main__":
    main()
