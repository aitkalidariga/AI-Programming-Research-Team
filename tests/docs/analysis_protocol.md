# Task 3 - Data Analysis and Reproducibility Protocol

The study uses real consent-filtered bilingual survey aggregates.
The statistical analysis is exploratory and observational.

## Survey analysis

1. Prepare aggregates locally using src/prepare_data.py.
2. Exclude non-consenting responses and validate category codes.
3. Preserve valid-response denominators and missing values.
4. Calculate descriptive statistics.
5. Apply three two-sided Spearman tests and one Mann-Whitney U test.
6. Apply Holm correction across four tests at alpha = 0.05.
7. Calculate individual 95% bootstrap confidence intervals using
   5,000 resamples and random seed 42.

## Technical benchmark

1. Compare expansion-based and weighted aggregation.
2. Use identical real aggregate input for both methods.
3. Verify the sample before performance measurement.
4. Run 5 warm-up and 40 evaluation runs per method.
5. Execute 100 function calls per run.
6. Alternate execution order.
7. Measure execution time using perf_counter_ns.
8. Exclude warm-up records from statistical analysis.
9. Calculate mean, SD, median, P25, P75, P95 and P99.
10. Calculate bootstrap 95% confidence intervals for median latency.
11. Require identical outputs and zero errors.

## Reproduction

- Install pinned dependencies.
- Run: python run_all.py
- Test: python -m unittest discover -s tests -v
- Execute notebooks/01_data_analysis.ipynb.
- Verify PDF and 300 DPI PNG exports.
- Verify GitHub Actions and Docker execution.

## Ethics and limitations

Never publish raw participant responses, emails, timestamps
or verbatim free text. Confirm aggregate publication permission.

Technical benchmark latency is not student task completion time.
The survey cannot establish causality, objective correctness
or long-term learning effects.
