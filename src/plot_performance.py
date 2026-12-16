"""Visualize measured benchmark performance."""

import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]


def main():
    figures = ROOT / "reports/figures"
    figures.mkdir(parents=True, exist_ok=True)

    with (ROOT / "data/processed/metrics_summary.csv").open(
        encoding="utf-8"
    ) as f:
        rows = list(csv.DictReader(f))

    labels = ["Baseline", "Proposed"]
    colors = ["#D55E00", "#0072B2"]

    def save(fig, name):
        fig.tight_layout()
        fig.savefig(
            figures / (name + ".pdf"),
            bbox_inches="tight"
        )
        fig.savefig(
            figures / (name + ".png"),
            dpi=300,
            bbox_inches="tight"
        )
        plt.close(fig)

    medians = [float(r["median_us"]) for r in rows]

    lower = [
        m - float(r["ci_lower_us"])
        for m, r in zip(medians, rows)
    ]

    upper = [
        float(r["ci_upper_us"]) - m
        for m, r in zip(medians, rows)
    ]

    fig, ax = plt.subplots(figsize=(5.5, 3.8))

    bars = ax.bar(
        labels, medians,
        yerr=[lower, upper],
        capsize=6,
        color=colors,
        edgecolor="black",
        width=0.55
    )

    bars[0].set_hatch("//")

    ax.set_ylabel("Execution time (microseconds)")
    ax.set_title("Median latency with 95% bootstrap CI")
    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    save(fig, "benchmark_latency_ci")

    records = [
        json.loads(line)
        for line in (
            ROOT / "data/raw/test_run.jsonl"
        ).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    values = [
        [
            r["latency_us"]
            for r in records
            if r["phase"] == "evaluation"
            and r["method"] == method
            and r["correct"]
            and r["error"] is None
            and r["latency_us"] is not None
            and 0 < r["latency_us"] < float("inf")
        ]
        for method in ["baseline", "proposed"]
    ]

    fig, ax = plt.subplots(figsize=(5.5, 3.8))

    boxes = ax.boxplot(
        values,
        tick_labels=labels,
        patch_artist=True,
        medianprops={"color": "black", "linewidth": 2}
    )

    for patch, color, hatch in zip(
        boxes["boxes"], colors, ["//", ""]
    ):
        patch.set_facecolor(color)
        patch.set_hatch(hatch)
        patch.set_alpha(0.7)

    ax.set_ylabel("Execution time (microseconds)")
    ax.set_title("Evaluation latency distribution")
    ax.grid(axis="y", alpha=0.2)

    save(fig, "benchmark_distribution")

    print("Benchmark figures saved successfully")


if __name__ == "__main__":
    main()
