# Task 3 — Real Survey Analysis
Yerkindik Ailen and Aitkali Dariga | Research Methods

## Data quality and sample
68 submissions; 1 non-consenting response excluded; 67 included (37 Kazakh, 30 Russian). 62 respondents reported using AI at least rarely. For Q8, one of those 62 selected a non-applicable option, leaving 61 valid answers. All 62 AI users have Q9 and Q10 answers. No missing or non-applicable responses are replaced by zero. No raw personal information is released.

## Descriptive results
Among all 67 consenting respondents, 42 (62.7%) use AI often or daily; 29 (43.3%) mainly use hints, 20 (29.9%) mixed approaches, 11 (16.4%) mainly work without AI and 7 (10.4%) mainly use ready-made code. 36/67 (53.7%) identify hints and explanations as the most effective learning approach. Among AI users, 55/61 (90.2%) report faster completion; 34/62 (54.8%) understand AI-generated code often or always; 16/62 (25.8%) report that they can solve a similar task fully and correctly independently. These denominators differ by eligibility and valid response. Q12: 29/61 (47.5%) report improved understanding, including uncertain responses in the valid denominator.

## Exploratory analysis
| RQ | Method | n | Effect | Raw p | Holm p |
|---|---|---:|---:|---:|---:|
| RQ1 frequency vs perceived speed | Spearman | 61 | 0.341 | 0.0072 | 0.0289 |
| RQ2a frequency vs understanding | Spearman | 62 | 0.178 | 0.1675 | 0.5024 |
| RQ2b frequency vs independent accuracy | Spearman | 62 | -0.040 | 0.7564 | 1.0000 |
| RQ3 hints vs solutions | Mann–Whitney U | 28 / 7 | -0.148 | 0.5256 | 1.0000 |

For RQ3, U = 83.5; effect is rank-biserial correlation (positive favors hints). Both groups have a median self-reported accuracy of 4/5. Tests are two-sided and Holm-adjusted across all four. The revised hypotheses and tests are exploratory because they were developed after responses were collected.

## Interpretation
RQ1 shows a positive association with perceived task speed at adjusted alpha = 0.05. RQ2 and RQ3 do not provide statistically significant evidence of the proposed associations/difference; they do not prove absence of an effect. Hints are a popular learning preference but the data do not demonstrate that hints improve independent performance. The small solutions group and potential confounding limit inference. No objective task scores, time measurements or long-term retention were collected.

## Reproducibility
Run `python run_all.py` after installing pinned requirements. The aggregate input contains sufficient pairwise counts to reproduce the four tests and figures, subject to permission to release aggregate data. The original survey export remains private. See README and Data Dictionary. Generated CSV files and vector figures are the authoritative numerical output.

## Scientific visualization and notebook

![Perceived speed](reports/figures/perceived_speed.png)

![Independent accuracy by AI approach](reports/figures/hints_vs_solutions.png)

Vector exports: [speed](reports/figures/perceived_speed.pdf), [group comparison](reports/figures/hints_vs_solutions.pdf).

[Notebook](notebooks/01_data_analysis.ipynb) · [Domain model](docs/domain_model.md) · [Protocol](tests/docs/analysis_protocol.md).

The previous synthetic demonstration is available in the historical [v1.0.0-task3 release](https://github.com/aitkalidariga/AI-Programming-Research-Team/releases/tag/v1.0.0-task3); its results are not student observations.

## Bootstrap Confidence Intervals

| Research question | Effect | Individual 95% CI |
|---|---:|---:|
| RQ1 | 0.3406 | [0.0893, 0.5708] |
| RQ2a | 0.1775 | [-0.1003, 0.4423] |
| RQ2b | -0.0402 | [-0.3265, 0.2474] |
| RQ3 | -0.1480 | [-0.6888, 0.4592] |

Percentile bootstrap: 5,000 resamples, seed 42.
These intervals are not adjusted for multiple comparisons.

![Effect sizes and confidence intervals](reports/figures/effect_sizes_ci.png)

## Technical Performance Benchmark

| Component | Baseline | Proposed |
|---|---|---|
| Method | Expansion-based aggregation | Weighted aggregation |
| Warm-up runs | 5 | 5 |
| Evaluation runs | 40 | 40 |
| Calls per run | 100 | 100 |
| Correctness requirement | Exact match | Exact match |
| Maximum acceptable error rate | 0% | 0% |

Warm-up runs are excluded from statistical analysis.
Latency is measured in microseconds per function call,
averaged within each run.

The processed results include mean, SD, median, quartiles,
P95, P99, bootstrap confidence intervals and error rate.

[Benchmark metrics](data/processed/metrics_summary.csv)

![Latency with confidence intervals](reports/figures/benchmark_latency_ci.png)

![Latency distribution](reports/figures/benchmark_distribution.png)

The benchmark is a separate computational experiment,
not a comparison of student learning outcomes.
