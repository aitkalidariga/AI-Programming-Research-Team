# Task 3 Domain Model — C4 Component View

**Research:** The Impact of Generative AI Assistance on Programming Learning Effectiveness Among Undergraduate Students

**Authors:** Yerkindik Ailen and Aitkali Dariga

## Component diagram

```mermaid
flowchart TD
 A[Students: bilingual Google Forms] --> B[Private Excel export]
 B --> C[prepare_data.py: consent, validation and coding]
 C --> D[Survey aggregate counts and pairwise tables]
 D --> E[benchmark.py: descriptive and rank-based analysis]
 E --> F[Results CSV and analysis log]
 E --> G[PDF and PNG figures]
 F --> H[Jupyter notebook and research report]
 G --> H
```

| Component | Responsibility | Measurement |
|---|---|---|
| Google Forms | Collect voluntary responses | Q5 use frequency; Q7 usual approach; Q8 speed; Q9 understanding; Q10 independent accuracy |
| Private data preparation | Exclude non-consenting responses; harmonize languages; validate categories | 68 submissions; 67 included; 62 AI users |
| Aggregate storage | Retain marginal and pairwise counts, not participant-level records | Valid counts, missing responses |
| Statistical analysis | Reproduce four exploratory tests | Spearman rho, Mann–Whitney U, rank-biserial effect, Holm-adjusted p-values |
| Notebook and exports | Present reproducible results | CSV tables and vector/raster figures |

Q10 is ordinal self-reported accuracy (1–5), not objectively measured correctness. Q8 is perceived speed, not minutes. Groups are self-selected. No experimental baseline, warm-up, timed tasks or code tests were conducted in the survey. The earlier synthetic model belongs to the historical v1.0.0-task3 release and is not used in the current analysis.



## Extended Reproducibility Architecture

~~~mermaid
flowchart TD
    A[Real survey aggregates] --> B[run_all.py]
    B --> C[Survey statistical analysis]
    B --> D[Technical performance benchmark]
    C --> E[Hypothesis tests and Holm correction]
    C --> F[Bootstrap confidence intervals]
    D --> G[Baseline expansion]
    D --> H[Proposed weighted aggregation]
    G --> I[Raw timing logs]
    H --> I
    I --> J[Performance statistics and guardrails]
    E --> K[Scientific figures and CSV files]
    F --> K
    J --> K
    K --> L[Jupyter Notebook and research report]
    M[GitHub Actions and Docker] --> B
~~~

| Component | Responsibility |
|---|---|
| run_all.py | Complete reproducible pipeline |
| uncertainty.py | Bootstrap confidence intervals |
| performance_benchmark.py | Real execution-time measurements |
| performance_analysis.py | Median, SD, percentiles and error rate |
| plot_performance.py | Benchmark scientific figures |
| GitHub Actions | Automated reproducibility checks |
| Docker | Consistent execution environment |

The survey remains observational. The separate technical benchmark
compares computational methods and does not measure student performance.
