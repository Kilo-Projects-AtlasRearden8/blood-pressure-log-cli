"""Blood pressure reading logger.

Education only. Not medical advice. Consult a clinician before making
any health decisions based on this tool.

Stores readings locally in JSON. No account, no network, no cloud sync.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

DEFAULT_STORAGE = Path.home() / ".bp_log" / "readings.json"
DISCLAIMER = "Education only. Not medical advice. Consult a clinician."

# Category rules follow common beginner education guidance (AHA-style).
# Order matters: most severe first. Each rule returns True when the reading
# falls into that category.
CATEGORY_RULES: list[tuple[str, callable]] = [
    ("Hypertensive Crisis", lambda s, d: s >= 180 or d >= 120),
    ("Stage 2", lambda s, d: s >= 140 or d >= 90),
    ("Stage 1", lambda s, d: s >= 130 or d >= 80),
    ("Elevated", lambda s, d: 120 <= s <= 129 and d < 80),
    ("Normal", lambda s, d: s < 120 and d < 80),
]

CATEGORY_DESCRIPTIONS = {
    "Normal": "Below 120/80. Generally considered normal.",
    "Elevated": "120-129 over below 80. Tends to get worse unless steps are taken.",
    "Stage 1": "130-139 over 80-89. High blood pressure, first stage.",
    "Stage 2": "140 or higher over 90 or higher. High blood pressure, second stage.",
    "Hypertensive Crisis": "Higher than 180 over 120. A possible medical emergency.",
}


def classify(systolic: int, diastolic: int) -> str:
    """Return the education-only category for a reading."""
    for category, rule in CATEGORY_RULES:
        if rule(systolic, diastolic):
            return category
    return "Normal"


def validate_value(value: int, field: str) -> None:
    if value <= 0 or value > 300:
        raise ValueError(f"{field} must be between 1 and 300, got {value}")


def make_reading(
    systolic: int, diastolic: int, pulse: int | None, notes: str | None
) -> dict[str, Any]:
    validate_value(systolic, "systolic")
    validate_value(diastolic, "diastolic")
    if pulse is not None:
        validate_value(pulse, "pulse")
    return {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "systolic": systolic,
        "diastolic": diastolic,
        "pulse": pulse,
        "notes": notes or "",
        "category": classify(systolic, diastolic),
    }


def load_readings(storage: Path) -> list[dict[str, Any]]:
    if not storage.exists():
        return []
    try:
        with storage.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (json.JSONDecodeError, OSError):
        return []
    readings = data.get("readings", []) if isinstance(data, dict) else []
    if not isinstance(readings, list):
        return []
    return readings


def save_readings(storage: Path, readings: list[dict[str, Any]]) -> None:
    storage.parent.mkdir(parents=True, exist_ok=True)
    with storage.open("w", encoding="utf-8") as handle:
        json.dump({"readings": readings}, handle, indent=2)


def add_reading(
    storage: Path, systolic: int, diastolic: int, pulse: int | None, notes: str | None
) -> dict[str, Any]:
    readings = load_readings(storage)
    reading = make_reading(systolic, diastolic, pulse, notes)
    readings.append(reading)
    save_readings(storage, readings)
    return reading


def format_reading(reading: dict[str, Any], index: int | None = None) -> str:
    prefix = f"{index}. " if index is not None else ""
    pulse = f", pulse {reading['pulse']}" if reading.get("pulse") else ""
    notes = f" | {reading['notes']}" if reading.get("notes") else ""
    return (
        f"{prefix}{reading['timestamp']} - "
        f"{reading['systolic']}/{reading['diastolic']}{pulse} "
        f"[{reading['category']}]{notes}"
    )


def summary(readings: list[dict[str, Any]]) -> dict[str, Any]:
    if not readings:
        return {
            "count": 0,
            "category_counts": {cat: 0 for cat, _ in CATEGORY_RULES},
        }
    systolic_values = [r["systolic"] for r in readings]
    diastolic_values = [r["diastolic"] for r in readings]
    category_counts: dict[str, int] = {cat: 0 for cat, _ in CATEGORY_RULES}
    for reading in readings:
        category_counts[reading["category"]] = (
            category_counts.get(reading["category"], 0) + 1
        )
    return {
        "count": len(readings),
        "first": readings[0]["timestamp"],
        "last": readings[-1]["timestamp"],
        "avg_systolic": round(sum(systolic_values) / len(systolic_values), 1),
        "avg_diastolic": round(sum(diastolic_values) / len(diastolic_values), 1),
        "min_systolic": min(systolic_values),
        "max_systolic": max(systolic_values),
        "min_diastolic": min(diastolic_values),
        "max_diastolic": max(diastolic_values),
        "category_counts": category_counts,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="bp_log",
        description="Log blood pressure readings locally (education only, not medical advice).",
    )
    parser.add_argument(
        "--storage",
        default=str(DEFAULT_STORAGE),
        help="Path to the JSON storage file (default: ~/.bp_log/readings.json)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a blood pressure reading")
    add_parser.add_argument("--systolic", type=int, required=True)
    add_parser.add_argument("--diastolic", type=int, required=True)
    add_parser.add_argument("--pulse", type=int, default=None)
    add_parser.add_argument("--notes", type=str, default=None)

    subparsers.add_parser("list", help="List logged readings")
    subparsers.add_parser("summary", help="Show a summary report")
    subparsers.add_parser("categories", help="Show category reference")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    storage = Path(args.storage)

    if args.command == "add":
        try:
            reading = add_reading(
                storage, args.systolic, args.diastolic, args.pulse, args.notes
            )
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        print(format_reading(reading))
        print(DISCLAIMER)
        return 0

    if args.command == "list":
        readings = load_readings(storage)
        if not readings:
            print("No readings stored yet.")
        else:
            for index, reading in enumerate(readings, start=1):
                print(format_reading(reading, index))
        return 0

    if args.command == "summary":
        readings = load_readings(storage)
        report = summary(readings)
        if report["count"] == 0:
            print("No readings to summarize.")
            print(DISCLAIMER)
            return 0
        print(f"Total readings: {report['count']}")
        print(f"First: {report['first']}")
        print(f"Last: {report['last']}")
        print(
            f"Average: {report['avg_systolic']}/{report['avg_diastolic']} "
            f"(systolic range {report['min_systolic']}-{report['max_systolic']}, "
            f"diastolic range {report['min_diastolic']}-{report['max_diastolic']})"
        )
        print("By category:")
        for category, _ in CATEGORY_RULES:
            print(f"  {category}: {report['category_counts'].get(category, 0)}")
        print(DISCLAIMER)
        return 0

    if args.command == "categories":
        print("Blood pressure categories (education only, not medical advice):")
        for category, _ in CATEGORY_RULES:
            print(f"  {category}: {CATEGORY_DESCRIPTIONS[category]}")
        print(DISCLAIMER)
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
