"""Run the complete survey analysis and export figures."""
try:
    from .process_data import analyze, holm, expand, validate
    from .visualize import visualize
    from .uncertainty import main as calculate_ci
    from .plot_uncertainty import plot_effects
except ImportError:
    from process_data import analyze, holm, expand, validate
    from visualize import visualize
    from uncertainty import main as calculate_ci
    from plot_uncertainty import plot_effects


def main():
    data, groups, figures = analyze()
    calculate_ci()
    visualize(data, groups, figures)
    plot_effects(figures.parents[1] / "results", figures)


if __name__ == "__main__":
    main()
