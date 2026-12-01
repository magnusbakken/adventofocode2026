import sys
from pathlib import Path


def input_path(day: int, sample: bool | None = None) -> Path:
    if sample is None:
        sample = len(sys.argv) > 1 and sys.argv[1] == "sample"
    prefix = "sample_" if sample else ""
    filename = f"{prefix}input_{day:02d}.txt"
    return Path(__file__).resolve().parent / filename
