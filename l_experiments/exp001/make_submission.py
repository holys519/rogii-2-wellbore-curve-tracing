#!/usr/bin/env python3
"""Build a valid empty-curve baseline from Kaggle's sample submission."""

from __future__ import annotations

import csv
import json
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SAMPLE = ROOT / "data" / "raw" / "sample_submission.csv"
OUTPUT = ROOT / "outputs" / "exp001" / "submission.csv.zip"


def main() -> None:
    if not SAMPLE.is_file():
        raise FileNotFoundError(f"Download sample_submission.csv to {SAMPLE}")

    with SAMPLE.open(newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames != ["id", "curves"]:
            raise ValueError(f"Unexpected sample submission columns: {reader.fieldnames}")
        ids = [row["id"] for row in reader]

    if not ids or len(ids) != len(set(ids)):
        raise ValueError("Sample submission must contain unique, non-empty IDs")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    csv_path = OUTPUT.parent / "submission.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as target:
        writer = csv.writer(target, lineterminator="\n")
        writer.writerow(["id", "curves"])
        writer.writerows((well_id, json.dumps([], separators=(",", ":"))) for well_id in ids)

    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.write(csv_path, arcname="submission.csv")
    csv_path.unlink()
    print(f"Wrote {OUTPUT} with {len(ids)} wells and empty curve lists")


if __name__ == "__main__":
    main()
