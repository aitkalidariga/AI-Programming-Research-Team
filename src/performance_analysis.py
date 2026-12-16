"""Analyze measured performance after excluding warm-up runs."""

import csv
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SEED = 42
N_RESAMPLES = 5000


def main():
    source = ROOT / "data/raw/test_run.jsonl"

    records = [
        json.loads(line)
        for line in source.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    evaluation = [
        r for r in records
        if r["phase"] == "evaluation"
    ]

    rng = np.random.default_rng(SEED)
    summary = []

    for method in ["baseline", "proposed"]:
        runs = [
            r for r in evaluation
            if r["method"] == method
        ]

        valid = [
            r["latency_us"]
            for r in runs
            if r["correct"]
            and r["error"] is None
            and r["latency_us"] is not None
            and np.isfinite(r["latency_us"])
            and r["latency_us"] > 0
        ]

        values = np.asarray(valid, dtype=float)

        if len(values) < 2:
            raise ValueError(
                f"Insufficient valid runs: {method}"
            )

        failures = len(runs) - len(values)
        error_rate = 100 * failures / len(runs)

        samples = rng.choice(
            values,
            size=(N_RESAMPLES, len(values)),
            replace=True
        )

        medians = np.median(samples, axis=1)
        low, high = np.percentile(medians, [2.5, 97.5])

        row = {
            "method": method,
            "evaluation_runs": len(runs),
            "valid_runs": len(values),
            "mean_us": np.mean(values),
            "sd_us": np.std(values, ddof=1),
            "median_us": np.median(values),
            "p25_us": np.percentile(values, 25),
            "p75_us": np.percentile(values, 75),
            "p95_us": np.percentile(values, 95),
            "p99_us": np.percentile(values, 99),
            "ci_lower_us": low,
            "ci_upper_us": high,
            "failures": failures,
            "error_rate_percent": error_rate
        }

        summary.append(row)

        print(f"\nMethod: {method}")

        for key, value in row.items():
            if key != "method":
                print(f"{key}: {value:.4f}")

    output = ROOT / "data/processed"
    output.mkdir(parents=True, exist_ok=True)

    with (output / "metrics_summary.csv").open(
        "w", encoding="utf-8", newline=""
    ) as f:
        writer = csv.DictWriter(
            f, fieldnames=list(summary[0].keys())
        )
        writer.writeheader()
        writer.writerows(summary)

    speedup = (
        summary[0]["median_us"]
        / summary[1]["median_us"]
    )

    print(f"\nMedian speedup: {speedup:.3f}x")
    print("Warm-up records excluded:", len(records) - len(evaluation))
    print("Saved: data/processed/metrics_summary.csv")


if __name__ == "__main__":
    main()
