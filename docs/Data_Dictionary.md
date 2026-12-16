# Data dictionary
Input: `data/survey_aggregates.json`. No participant-level rows. `labels` defines the 1-based category encoding. `all_counts` contains all consenting respondents; `ai_user_counts` contains eligible AI users (Q5 > 1). `missing` means blank or non-applicable, not zero. `pairs` stores [frequency code, outcome code, count]; `method_independent` stores [method code, independent accuracy code, count]. Joint tables are separate and do not link across outcomes. `tools_counts` is multiple-response counts, not mutually exclusive categories. Q15 free text is excluded from analysis and publication.

| Variable | Question | Coding |
|---|---|---|
| year | Q2 | 1–4 |
| experience | Q3 | 1 <6 months, 2 6–12 months, 3 1–2 years, 4 >2 years |
| skill | Q4 | 1 beginner, 2 intermediate, 3 advanced |
| frequency | Q5 | 1 never, 2 rarely, 3 sometimes, 4 often, 5 daily |
| tools | Q6 | Multiple selections; English tool names, Other |
| method | Q7 | 1 No AI, 2 AI Hints, 3 AI Solutions, 4 Mixed (nominal) |
| speed | Q8 | 1 slower, 2 no change, 3 slightly faster, 4 much faster |
| understanding | Q9 | 1 never, 2 rarely, 3 sometimes, 4 often, 5 always |
| independent | Q10 | 1 cannot complete, 2 many errors, 3 partially, 4 minor errors, 5 fully correct |
| confidence | Q11 | 1–5 as recorded |
| understanding_effect | Q12 | 1 worsens, 2 no change, 3 improves, 4 unsure (nominal) |
| difficulty | Q13 | 1 never to 5 always |
| preferred | Q14 | Same nominal categories as Q7 |

Q8–Q10 inferential analyses exclude Q5=never; Q8 non-applicable is excluded pairwise. Q7 groups represent usual approaches, not controlled interventions. Q12 is summarized descriptively only. Percentages use the valid-response denominator shown in the outputs. The raw export is not part of the repository.
