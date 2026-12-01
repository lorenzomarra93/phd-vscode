"""generate_free_projection_timeline.py — CRE v2 runner.

Reads a MusicXML score and produces the per-voice spatial timeline using the
free projection geometry (R1: x via centroid-anchored projection; R2: y via
inverted dynamics).

Usage:
    python scripts/generate_free_projection_timeline.py --score path/to/score.musicxml \
        [--output outputs/free_projection_<timestamp>.csv]
"""

from __future__ import annotations

import argparse
import logging
import sys
from datetime import datetime, timezone
from pathlib import Path

_PIPELINE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PIPELINE_ROOT / "src"))

from cre.free_projection import run_pipeline

LOGGER = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")


_DEFAULT_OUTPUT_DIR = _PIPELINE_ROOT / "outputs"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="CRE v2 — Free projection: score → per-voice spatial timeline CSV.",
    )
    parser.add_argument("--score", required=True, help="Path to MusicXML file.")
    parser.add_argument(
        "--output",
        default=None,
        help="Path for output CSV. Defaults to outputs/free_projection_<timestamp>.csv",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    score_path = Path(args.score).expanduser().resolve()
    if not score_path.exists():
        raise FileNotFoundError(f"Score not found: {score_path}")

    if args.output is None:
        _DEFAULT_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        ts_label = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
        output_path = _DEFAULT_OUTPUT_DIR / f"free_projection_{ts_label}.csv"
    else:
        output_path = Path(args.output).expanduser().resolve()

    df, _ = run_pipeline(score_path, output_csv=output_path)

    LOGGER.info("=" * 60)
    LOGGER.info("Pipeline complete.")
    LOGGER.info("  Rows:     %d", len(df))
    LOGGER.info("  Voices:   %s", sorted(df["object_id"].unique()))
    LOGGER.info("  Duration: %.2f s", df["timestamp_s"].max())
    LOGGER.info("=" * 60)
    LOGGER.info("Per-voice statistics (active events only):")
    grouped = df[df["is_active"]].groupby("object_id").agg(
        mean_x=("x", "mean"),
        std_x=("x", "std"),
        mean_z=("z", "mean"),
        std_z=("z", "std"),
        n=("x", "count"),
    )
    for obj_id, row in grouped.iterrows():
        LOGGER.info(
            "  %-12s  mean_x=%+.3f  std_x=%.3f  mean_z=%+.3f  std_z=%.3f  n=%d",
            obj_id, row["mean_x"], row["std_x"], row["mean_z"], row["std_z"], int(row["n"]),
        )
    LOGGER.info("Global mean_x (active events) = %+.4f", df[df["is_active"]]["x"].mean())
    LOGGER.info("Global mean_z (active events) = %+.4f", df[df["is_active"]]["z"].mean())


if __name__ == "__main__":
    main()
