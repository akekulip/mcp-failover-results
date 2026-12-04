"""Summarize measured forwarding outcomes. Philip Akekudaga."""
from pathlib import Path
import csv

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
INK = "#172f45"
BLUE = "#226896"
ORANGE = "#b34e1f"
MUTED = "#546676"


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

    fig, (paths, latency) = plt.subplots(2, 1, figsize=(8.4, 5.4), height_ratios=[1.6, 1])
    fig.subplots_adjust(left=.18, right=.93, top=.83, bottom=.16, hspace=.85)
    fig.suptitle("Selective failover during partial loss", x=.055, ha="left",
                 fontsize=19, fontweight="bold", color=INK)
    paths.set_title("Where each test class went", loc="left", fontsize=12, color=INK)
    for y, row in enumerate(routes):
        path_index = ["Primary", "Backup"].index(row["observed_path"])
        paths.scatter(path_index, y, s=125, color=BLUE if path_index == 0 else ORANGE)
    paths.set_yticks(range(len(routes)), [row["traffic_class"] for row in routes])
    paths.set_xticks([0, 1], ["Primary path", "Backup path"])
    paths.set(xlim=(-.2, 1.2), ylim=(len(routes)-.5, -.5))
    paths.grid(axis="y", color="#e1e6eb")
    paths.set_axisbelow(True)

    latency.set_title("Detected gap to first rerouted packet", loc="left", fontsize=12, color=INK)
    latency.hlines(0, low, high, color=BLUE, linewidth=4)
    latency.scatter([low, median, high], [0, 0, 0], s=[40, 105, 40], color=[BLUE, ORANGE, BLUE], zorder=3)
    for x, label in zip(stats, ["Minimum", "Median", "Maximum"]):
        latency.annotate(f"{label}\n{x:.3f} ms", (x, 0), xytext=(0, 13),
                         textcoords="offset points", ha="center", color=INK, fontsize=10)
    latency.set(xlim=(low-.32, high+.32), ylim=(-.55, .95), yticks=[], xticks=[])
    for ax in (paths, latency):
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, colors=MUTED)
    fig.text(.055, .065, "Intel Tofino-1 lab test  |  Timing starts at detection on the switch clock.",
             fontsize=10, color=MUTED)
    fig.text(.96, .018, "Philip Akekudaga", ha="right", fontsize=8, color=MUTED)
    fig.savefig(ROOT / "results.png", dpi=180, facecolor="white", metadata={"Author": "Philip Akekudaga"})
    print(f"Test packets by path: {counts}. Median after detection: {median:.3f} ms.")


if __name__ == "__main__":
    main()
