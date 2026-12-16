"""Run the complete survey analysis and export figures."""
try:
    from .process_data import analyze, holm, expand, validate
    from .visualize import visualize
except ImportError:
    from process_data import analyze, holm, expand, validate
    from visualize import visualize

def main():
    visualize(*analyze())

if __name__ == "__main__":
    main()
