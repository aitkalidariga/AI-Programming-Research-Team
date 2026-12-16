"""Reproduce the complete research pipeline."""

from src.benchmark import main as survey_analysis
from src.performance_benchmark import main as benchmark
from src.performance_analysis import main as performance_analysis
from src.plot_performance import main as performance_figures


def main():
    print("=== Survey analysis ===")
    survey_analysis()

    print("=== Performance benchmark ===")
    benchmark()

    print("=== Performance statistics ===")
    performance_analysis()

    print("=== Performance figures ===")
    performance_figures()

    print("=== Pipeline completed successfully ===")


if __name__ == "__main__":
    main()
