# Task 3 — Data Analysis and Reproducibility Protocol

This observational, bilingual survey uses consent-filtered aggregates. The revised analysis is exploratory.

1. Prepare real survey aggregates locally with `python src/prepare_data.py path/to/private-survey.xlsx`. Never publish raw exports, emails or free text. Confirm aggregate publication permission.
2. Validate counts and category codes, and distinguish non-applicable responses from numeric scores.
3. Run `python src/benchmark.py`: descriptive counts and valid percentages; three two-sided Spearman tests and one two-sided Mann–Whitney U test; Holm correction across four tests.
4. Run `python -m unittest discover -s tests -v` to verify encoding, count integrity, pair expansion and multiple-testing adjustment.
5. Open or execute `notebooks/01_data_analysis.ipynb` after installing `requirements-task3.txt`. It reproduces the same analysis and displays CSV outputs and figures.
6. GitHub Actions runs the script, tests, notebook and Docker build/run.

See `docs/Data_Dictionary.md` and `docs/Task3_Analysis.md` for exact variables, denominators and limitations. No causal conclusion, measured time, error rates or independent task scores can be derived from the survey.
