import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot_effects(results, figures):
    with (results / "hypothesis_tests.csv").open(
        encoding="utf-8"
    ) as f:
        effects = list(csv.DictReader(f))

    with (results / "confidence_intervals.csv").open(
        encoding="utf-8"
    ) as f:
        intervals = {
            row["question"]: row
            for row in csv.DictReader(f)
        }

    labels = [
        "RQ1: Speed",
        "RQ2a: Understanding",
        "RQ2b: Independent accuracy",
        "RQ3: Hints vs solutions"
    ]

    fig, ax = plt.subplots(figsize=(7.5, 3.8))

    for i, row in enumerate(effects):
        effect = float(row["effect"])
        ci = intervals[row["question"]]
        low = float(ci["ci_lower"])
        high = float(ci["ci_upper"])

        ax.hlines(i, low, high, color="#0072B2", linewidth=2)
        ax.plot([low, high], [i, i], "|", color="#0072B2")
        ax.plot(effect, i, "o", color="#0072B2")

    ax.axvline(0, color="gray", linestyle="--")
    ax.set_yticks(range(len(labels)), labels)
    ax.invert_yaxis()
    ax.set_xlim(-1, 1)
    ax.set_xlabel("Effect size")
    ax.set_title("Effect sizes with 95% bootstrap confidence intervals")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()
    fig.savefig(figures / "effect_sizes_ci.pdf", bbox_inches="tight")
    fig.savefig(figures / "effect_sizes_ci.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
