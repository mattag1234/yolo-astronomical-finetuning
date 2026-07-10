"""CLI: download the Galaxy Zoo dataset into data/raw/.

Usage:
    python scripts/download_data.py
"""
from __future__ import annotations

import logging
from pathlib import Path

from galaxy_detection.data.download import download_galaxy_zoo

COMPETITION = "galaxy-zoo-the-galaxy-challenge"

# Only the files we actually need for galaxy detection.
FILES = [
    {"archive": "images_training_rev1.zip", "extracted": "images_training_rev1"},
    {"archive": "training_solutions_rev1.zip", "extracted": "training_solutions_rev1.csv"},
]

RAW_DIR = Path("data/raw")


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    download_galaxy_zoo(COMPETITION, FILES, RAW_DIR)


if __name__ == "__main__":
    main()