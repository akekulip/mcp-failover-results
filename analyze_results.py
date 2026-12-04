"""Summarize measured forwarding outcomes. Philip Akekudaga."""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent

def read_rows(filename):
    with (ROOT / filename).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def main():
    routes = read_rows("paths.csv")
    timing, = read_rows("timing.csv")
    stats = [float(timing[key]) for key in ("minimum_ms", "median_ms", "maximum_ms")]
    low, median, high = stats
    if not low <= median <= high:
        raise ValueError("Expected ordered switch-clock summary statistics")

    counts = {"Primary": 0, "Backup": 0}
    for row in routes:
        if row["observed_path"] != row["expected_path"]:
            raise ValueError(f"Unexpected path for {row['traffic_class']}")
        counts[row["observed_path"]] += int(row["test_packets"])

    print(f"Test packets by path: {counts}. Median after detection: {median:.3f} ms.")


if __name__ == "__main__":
    main()
