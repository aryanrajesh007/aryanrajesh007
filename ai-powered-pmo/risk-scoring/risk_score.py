#!/usr/bin/env python3
"""Illustrative probability x impact risk scoring; uses fictional sample data."""
import csv
from pathlib import Path

THRESHOLDS = ((17, "Critical"), (10, "High"), (5, "Moderate"), (1, "Low"))

def priority(score: int) -> str:
    for minimum, label in THRESHOLDS:
        if score >= minimum:
            return label
    return "Unrated"

def main() -> None:
    source = Path(__file__).with_name("risks.csv")
    with source.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    print(f"{'ID':<10} {'RISK':<38} {'P':>2} {'I':>2} {'SCORE':>5}  PRIORITY")
    print("-" * 82)
    for row in rows:
        probability = int(row["probability"])
        impact = int(row["impact"])
        if not 1 <= probability <= 5 or not 1 <= impact <= 5:
            raise ValueError(f"{row['risk_id']}: probability and impact must be 1..5")
        score = probability * impact
        print(f"{row['risk_id']:<10} {row['title'][:38]:<38} {probability:>2} {impact:>2} {score:>5}  {priority(score)}")

if __name__ == "__main__":
    main()
