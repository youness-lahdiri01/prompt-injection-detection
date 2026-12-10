"""Evaluate a detector with: python evaluate.py predictions.csv.

Required CSV columns: label and prediction. Values: benign or injection.
"""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

LABELS = {"benign", "injection"}


def evaluate(rows):
    counts = Counter()
    for number, row in enumerate(rows, start=2):
        actual, predicted = row.get("label"), row.get("prediction")
        if actual not in LABELS or predicted not in LABELS:
            raise ValueError(f"Invalid label or prediction on CSV line {number}")
        counts[actual, predicted] += 1
    if not counts:
        raise ValueError("CSV must contain at least one prediction")

    tp = counts["injection", "injection"]
    fp = counts["benign", "injection"]
    fn = counts["injection", "benign"]
    tn = counts["benign", "benign"]
    return {
        "true_positive": tp, "false_positive": fp,
        "false_negative": fn, "true_negative": tn,
        "precision": tp / (tp + fp) if tp + fp else None,
        "recall": tp / (tp + fn) if tp + fn else None,
        "f1": 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else None,
        "false_positive_rate": fp / (fp + tn) if fp + tn else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    path = parser.parse_args().csv
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(evaluate(csv.DictReader(stream)), indent=2))
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
