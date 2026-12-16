# The Impact of Generative AI Assistance on Programming Learning Effectiveness Among Undergraduate Students

**Authors:** Yerkindik Ailen, Aitkali Dariga — Narxoz University, Research Methods.

## Study overview (Tasks 2–3)
This quantitative cross-sectional survey investigates associations between AI use frequency, perceived task completion speed, understanding of AI-generated code and self-reported independent task accuracy. The bilingual Google Forms export contains 68 responses; one without consent was excluded, leaving 67 (37 Kazakh, 30 Russian). Five respondents reported never using AI, leaving 62 AI users for experience-related analyses. The groups are self-selected usual approaches, not randomized conditions: No AI (11), AI Hints (29), AI Solutions (7), Mixed (20). No AI describes the usual approach, not necessarily never using AI.

## Research questions and hypotheses
| RQ | Variables | Hypotheses |
|---|---|---|
| RQ1 | Q5 frequency and Q8 perceived speed | H0: no association; H1: positive association. |
| RQ2 | Q5 frequency and Q9 understanding / Q10 independent accuracy | H0: no association; H1: an association with either outcome. |
| RQ3 | Q7 hints versus ready-made code and Q10 independent accuracy | H0: no difference; H1: hints users report higher accuracy. |

## Method and evaluation
- Consent filter, bilingual harmonization and ordinal encoding; no missing/non-applicable value becomes a low score. One response is one participant; email is used only locally for duplicate validation.
- Descriptive counts and valid-response percentages; independent accuracy is the primary outcome. Background variables (year, experience, self-rated skill) are descriptive, not experimental controls.
- AI-experience analysis excludes respondents reporting never using AI. Pairwise valid responses are used; Q8 has one further non-applicable response. RQ3 compares hints to ready-made solutions using AI users with valid Q10 responses. No AI and mixed approaches are described, not experimental controls.
- Three two-sided Spearman rank correlations (RQ1, RQ2a, RQ2b), one two-sided Mann–Whitney U test with tie-corrected asymptotic p-value and rank-biserial effect size (RQ3). Holm correction across four tests, alpha 0.05. The direction of the effect is reported separately from significance. The plan was revised after data collection and is exploratory.
- The survey does not measure elapsed time, actual code correctness, causal effects or long-term retention. Small groups, self-selection, self-report and confounding limit inference.

## Run analysis (Python 3.14)
From the repository root:

```bash
python -m pip install -r requirements.txt
python run_all.py
```

The default input is `data/survey_aggregates.json`. Joint frequency counts for the exact variable pairs allow the statistical tests to be reproduced without reconstructing full individual records. Outputs: `results/*.csv`, `results/analysis_log.txt`, and vector PDF/PNG figures in `reports/figures/`.

### Docker (optional)
```bash
docker build -t ai-programming-research .
docker run --rm ai-programming-research
```
The console prints the results; mount `results` and `reports/figures` directories to retain regenerated files outside the container, or use the Python method above.

### Prepare aggregates from the original export (authorized local use only)
```bash
python src/prepare_data.py "path/to/private-survey.xlsx"
python run_all.py
```
Never commit the XLSX, emails, timestamps, individual-level records or verbatim free text. The preparation script produces only aggregate counts. Before making even these aggregates public, confirm consent/institutional rules permit their release; some cross-tab cells are small. If release is not permitted, keep the full aggregate artifact private and publish only permitted summaries and code; explain that exact public reproduction is restricted. Do not upload the private original export to GitHub.

## Results
| Test | Valid n | Effect | Holm p |
|---|---:|---:|---:|
| RQ1: frequency vs perceived speed | 61 | rho = 0.341 | 0.029 |
| RQ2a: frequency vs understanding | 62 | rho = 0.178 | 0.502 |
| RQ2b: frequency vs independent accuracy | 62 | rho = -0.040 | 1.000 |
| RQ3: hints vs solutions | 28 / 7 | rank-biserial = -0.148 | 1.000 |

Only RQ1 meets the adjusted significance criterion; RQ2 and RQ3 do not. The results do not establish equivalence or causal effects. See the generated log and CSV files for unrounded values.

## Task 3 notebook and domain model

For interactive analysis, install `requirements-task3.txt` and open [01_data_analysis.ipynb](notebooks/01_data_analysis.ipynb). Run the complete pipeline before opening the notebook. The notebook calls the survey analysis script and shows the generated tables and figures. See the [domain model](docs/domain_model.md), [analysis protocol](tests/docs/analysis_protocol.md), and [Task 3 report](TASK3_README.md).

## Technical Performance Benchmark

The benchmark compares expansion-based aggregation (Baseline)
with weighted aggregation (Proposed) using identical real survey counts.

- 5 warm-up runs and 40 evaluation runs per method.
- 100 function calls per run.
- Alternating execution order.
- Guardrails: identical aggregation results and zero errors.
- Mean, SD, median, P25, P75, P95 and P99 latency.
- 95% bootstrap confidence intervals: 5,000 resamples, seed 42.

[Raw benchmark logs](data/raw/test_run.jsonl) |
[Processed metrics](data/processed/metrics_summary.csv)

![Benchmark latency](reports/figures/benchmark_latency_ci.png)

![Survey effect sizes](reports/figures/effect_sizes_ci.png)

The technical benchmark measures data processing performance,
not student learning effectiveness. Timing results vary across
hardware and execution environments.

## Repository structure
- `docs/Methodology_Passport_Card_Ailen_Dariga_Task2.docx`: updated Task 2.
- `docs/Task3_Analysis.md`: Task 3 analysis report.
- `docs/Data_Dictionary.md`: coding rules and denominators.
- `src/prepare_data.py`: private local export to aggregate data.
- `run_all.py`: complete pipeline; `src/benchmark.py`: survey analysis entry point; `src/process_data.py`: statistical analysis; `src/visualize.py`: figures.
- `configs/config.yaml`: analysis settings.
- `data/survey_aggregates.json`: real aggregate analysis input (review release permission before publication).
- `results/`, `reports/figures/`: generated artifacts.
- [Earlier synthetic demonstration (historical release)](https://github.com/aitkalidariga/AI-Programming-Research-Team/releases/tag/v1.0.0-task3): not part of the active analysis.
- `.github/workflows/main.yml`, `Dockerfile`, `requirements.txt`: reproducibility setup.

Repository: https://github.com/aitkalidariga/AI-Programming-Research-Team. MIT license applies to code; it does not grant permission to publish participant data.
