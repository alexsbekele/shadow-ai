# /instruments

| File | What it is |
|---|---|
| `questionnaire/developer-questionnaire.md` | Final developer questionnaire (21 items, Google Form) |
| `questionnaire/developer-questionnaire2.pdf` | PDF export of the Google Form |
| `questionnaire/google-form-link.md` | Link to the live form |
| `interview-guide/management-interview-guide.md` | Final management interview guide (7 questions + closing) |
| `interview-guide/management-interview-guide.pdf` | PDF export of the management interview guide |
| `instrument-sources.md` | Sources each item set was adapted from (APA 7) |

## The two instruments

| | Developer questionnaire | Management interview guide |
|---|---|---|
| Participants | Developers, QA and DevOps engineers in Addis Ababa | Team leads, senior engineers, IT/security managers |
| Format | Anonymous Google Form: multiple-choice, checkbox, 5-point Likert, one open-ended item | Semi-structured interview with optional probes |
| Length | 21 items, 10–15 min | 7 questions + closing, 20–30 min |
| Target n | 25–35 | 4–6 |

## How the instruments line up

The questionnaire gives the developer view and the interview guide gives the management view, so findings can be compared topic by topic (see `analysis/joint_display.md`).

| Topic | Questionnaire | Interview |
|---|---|---|
| AI tool use and approval status | Q5–Q9 | Q2, Q3 |
| Information shared with AI tools | Q10–Q11 | Q4 |
| Level of tool access | Q13 | Q6 |
| AI policy clarity | Q14–Q15 | Q1 |
| Access to approved tools | Q16–Q17 | Q2 |
| Workload and deadline pressure | Q18 | Q3 |
| Risk perception and safeguards | Q12, Q19, Q20 | Q4, Q5, Q6, Q7 |
| Open recommendations | Q21 | Q7, closing |

Each instrument file ends with its full item-to-research-question mapping. The questionnaire file also contains the skip logic and the coding guide used in analysis.

## Version log

| Version | Change |
|---|---|
| v0.1 | Initial drafts of both instruments |
| v0.2 | Simplified wording: 21-item Google Form, 7-question interview guide |
| v1.0 | Final markdown aligned with the form and PDF guide; skip logic, coding guide, and mapping added |
| v1.1 | Piloted the management interview guide (Dec 10, 2026; 3 peer proxies) and added clarifying probes to Q3 and Q4; see `../pilot-study/pilot-study-summary.md` |

## Keeping instruments and analysis in sync

`analysis/survey_analysis.py` reads the Google Form export, so it depends on the exact answer labels. If a label changes in the form (for example the Q3 experience bands or the Q9 frequency scale), update the script's coding in the same commit or note the change in the version log.

## Deployment Notes

* The Developer Questionnaire was deployed via Google Forms (`n = 16` submissions, `n = 14` consenting) without an automated 6- vs. 12-month experience cutoff (`Q3`) and without the optional Appendix items (`X1`–`X6`) or pre-deployment `Revision Notes` edits; all resulting analytical adjustments are documented in [analysis/analysis-plan.md](../analysis/analysis-plan.md).
* The Management Interview Guide was pilot-tested on December 10, 2026 (`pilot-study/pilot-study-summary.md`) and administered to `n = 3` technology leaders (`P01`–`P03`, files `data/raw/interviews/PO1.pdf`–`PO3.pdf`).
* All instrument references are verified and maintained in [references/references.md](../references/references.md).

## Ethics

Neither instrument collects names, emails, or employer names. Interviews use participant codes (`MGR-01`). Do not commit raw recordings, consent forms, or anything that could identify a participant.
