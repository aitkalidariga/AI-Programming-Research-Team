"""Benchmark two aggregation methods on real survey counts."""

import csv
import json
import platform
import sys
from pathlib import Path
from time import perf_counter_ns

ROOT = Path(__file__).resolve().parents[1]

WARMUP_RUNS = 5
EVALUATION_RUNS = 40
CALLS_PER_RUN = 100


def baseline(rows):
    groups = {}

    for frequency, speed, count in rows:
        groups.setdefault(frequency, []).extend(
            [speed] * count
        )

    return {
        key: (len(values), sum(values))
        for key, values in groups.items()
    }


def proposed(rows):
    groups = {}

    for frequency, speed, count in rows:
        total, score = groups.get(frequency, (0, 0))

        groups[frequency] = (
            total + count,
            score + speed * count
        )

    return groups


def main():
    data = json.loads(
        (ROOT / "data/survey_aggregates.json")
        .read_text(encoding="utf-8")
    )

    rows = data["pairs"]["speed"]

    sample_path = (
        ROOT / "data/sample/frequency_speed_sample.csv"
    )

    with sample_path.open(encoding="utf-8") as f:
        sample = [
            (
                int(r["frequency"]),
                int(r["speed"]),
                int(r["count"])
            )
            for r in csv.DictReader(f)
        ]

    assert baseline(sample) == proposed(sample)
    print("Sample smoke test: PASS")

    expected = baseline(rows)

    methods = [
        ("baseline", baseline),
        ("proposed", proposed)
    ]

    output = ROOT / "data/raw"
    output.mkdir(parents=True, exist_ok=True)

    records = []

    for phase, repetitions in [
        ("warmup", WARMUP_RUNS),
        ("evaluation", EVALUATION_RUNS)
    ]:
        for run in range(repetitions):

            order = methods if run % 2 == 0 else methods[::-1]

            for name, function in order:
                error = None
                correct = False
                elapsed = None

                try:
                    start = perf_counter_ns()

                    for _ in range(CALLS_PER_RUN):
                        result = function(rows)

                    elapsed = (
                        (perf_counter_ns() - start)
                        / CALLS_PER_RUN / 1000
                    )

                    correct = result == expected

                except Exception as exc:
                    error = type(exc).__name__

                records.append({
                    "phase": phase,
                    "run": run + 1,
                    "method": name,
                    "latency_us": elapsed,
                    "correct": correct,
                    "error": error,
                    "calls_per_run": CALLS_PER_RUN,
                    "respondents": sum(r[2] for r in rows),
                    "aggregate_rows": len(rows),
                    "python": platform.python_version(),
                    "os": platform.system(),
                    "architecture": platform.machine()
                })

    path = output / "test_run.jsonl"

    with path.open("w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record) + "\n")

    failures = sum(not r["correct"] for r in records)

    print("Warm-up records:", WARMUP_RUNS * 2)
    print("Evaluation records:", EVALUATION_RUNS * 2)
    print("Total records:", len(records))
    print("Guardrail failures:", failures)
    print("Saved:", path)

    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
