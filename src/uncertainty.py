import csv
import json
from pathlib import Path

import numpy as np
import yaml
from scipy.stats import rankdata

ROOT = Path(__file__).resolve().parents[1]
SEED = 42
N_RESAMPLES = 5000


def spearman_ci(x, y, rng):
    x, y = np.asarray(x), np.asarray(y)
    indices = rng.integers(0, len(x), (N_RESAMPLES, len(x)))

    rx = rankdata(x[indices], axis=1)
    ry = rankdata(y[indices], axis=1)

    rx -= rx.mean(axis=1, keepdims=True)
    ry -= ry.mean(axis=1, keepdims=True)

    denominator = np.sqrt(
        (rx ** 2).sum(axis=1) * (ry ** 2).sum(axis=1)
    )

    valid = denominator > 0
    effects = (rx[valid] * ry[valid]).sum(axis=1)
    effects = effects / denominator[valid]

    return np.percentile(effects, [2.5, 97.5]), len(effects)


def rank_biserial_ci(a, b, rng):
    a, b = np.asarray(a), np.asarray(b)

    sa = rng.choice(a, (N_RESAMPLES, len(a)), replace=True)
    sb = rng.choice(b, (N_RESAMPLES, len(b)), replace=True)

    differences = sa[:, :, None] - sb[:, None, :]
    effects = np.sign(differences).mean(axis=(1, 2))

    return np.percentile(effects, [2.5, 97.5]), len(effects)


def main():
    config = yaml.safe_load(
        (ROOT / "configs/config.yaml").read_text(encoding="utf-8")
    )
    data = json.loads(
        (ROOT / config["input_file"]).read_text(encoding="utf-8")
    )

    rng = np.random.default_rng(SEED)
    rows = []

    for rq, key in [
        ("RQ1", "speed"),
        ("RQ2a", "understanding"),
        ("RQ2b", "independent")
    ]:
        x, y = [], []

        for a, b, count in data["pairs"][key]:
            x.extend([a] * count)
            y.extend([b] * count)

        ci, valid = spearman_ci(x, y, rng)
        rows.append([rq, "Spearman rho", *ci, valid])

    groups = {2: [], 3: []}

    for method, score, count in data["method_independent"]:
        if method in groups:
            groups[method].extend([score] * count)

    ci, valid = rank_biserial_ci(groups[2], groups[3], rng)
    rows.append(["RQ3", "Rank-biserial", *ci, valid])

    output = ROOT / config["output_dir"]
    output.mkdir(parents=True, exist_ok=True)

    with (output / "confidence_intervals.csv").open(
        "w", encoding="utf-8", newline=""
    ) as f:
        writer = csv.writer(f)
        writer.writerow([
            "question", "effect_type", "ci_lower", "ci_upper",
            "valid_resamples", "requested_resamples", "seed"
        ])

        for rq, method, low, high, valid in rows:
            writer.writerow([
                rq, method, low, high, valid, N_RESAMPLES, SEED
            ])
            print(f"{rq}: 95% CI [{low:.4f}, {high:.4f}]")


if __name__ == "__main__":
    main()
