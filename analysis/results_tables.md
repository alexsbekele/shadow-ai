# Survey results tables (n = 14 consenting respondents)

Source: `data/processed/survey/survey_clean.csv`, produced by `analysis/survey_analysis.py`.
Form submissions: 16. Two respondents answered "No" to consent and were excluded. n = 14.
Q4 (organization type) has 13 valid answers (one blank). Q11 "Not sure" is missing in correlations (n = 13).

## Table 1. Respondent profile
| Characteristic | Category | n (%) |
|---|---|---|
| Role (n = 14) | Software developer/engineer | 10 (71.4) |
| | Other technical role | 4 (28.6) |
| Experience (n = 14) | Less than 6 months | 4 (28.6) |
| | 6 months to 1 year | 4 (28.6) |
| | 1-2 years | 5 (35.7) |
| | 3-5 years | 1 (7.1) |
| Organization (n = 13) | IT department | 4 (30.8) |
| | Software company | 4 (30.8) |
| | Other | 3 (23.1) |
| | Prefer not to say | 2 (15.4) |

## Table 2. AI use, information shared, tool access (n = 14)
| Item | Result, n (%) |
|---|---|
| Use AI tools for work | Yes 14 (100) |
| Tools used (select all) | Chat tools 12 (85.7); coding assistants 9 (64.3); editor plugins 5 (35.7); other 2 (14.3) |
| Main uses (select all) | Debugging 13 (92.9); writing code 11 (78.6); explaining code 9 (64.3); documentation 7 (50.0); testing 6 (42.9) |
| Tools approved | All 3 (21.4); some 6 (42.9); none 1 (7.1); not sure 4 (28.6) |
| Use of unapproved tools | Never 1 (7.1); occasionally 5 (35.7); sometimes 3 (21.4); often 2 (14.3); not sure 3 (21.4) |
| Information shared (select all) | General coding questions 13 (92.9); sample code 11 (78.6); error messages or logs 10 (71.4); work source code 7 (50.0); database structures 7 (50.0); customer-related 3 (21.4) |
| Share confidential information | Never 4 (28.6); rarely 4 (28.6); sometimes 5 (35.7); not sure 1 (7.1); often/always 0 |
| Remove identifying details first | Never 1 (7.1); rarely 3 (21.4); sometimes 4 (28.6); often 3 (21.4); always 3 (21.4) |
| Main way of accessing AI | Editor assistant 6 (42.9); website/browser 3 (21.4); tool that runs commands 3 (21.4); not sure 2 (14.3) |
| Checking AI-generated code | Review and test 10 (71.4); test only 3 (21.4); use without checking 1 (7.1) |
| Concern about sharing | Slightly 5 (35.7); moderately 6 (42.9); very 3 (21.4) |

Derived: any unapproved use (occasionally, sometimes, often) = 10 (71.4%).
Often/always remove identifiers = 6 (42.9%). Never/rarely = 4 (28.6%).

## Table 3. Workplace conditions (n = 14)
| Statement | Disagree (incl. strongly) | Neutral | Agree (incl. strongly) |
|---|---|---|---|
| Clear rules about AI tools (Q14) | 5 (35.7) | 5 (35.7) | 4 (28.6) |
| I know which tools are allowed (Q15) | 3 (21.4) | 5 (35.7) | 6 (42.9) |
| Organization provides suitable tools (Q16) | 5 (35.7) | 6 (42.9) | 3 (21.4) |
| Access to approved tools is difficult (Q17) | 2 (14.3) | 5 (35.7) | 7 (50.0) |
| Workload/deadlines encourage AI use (Q18) | 2 (14.3) | 3 (21.4) | 9 (64.3) |

## Table 4. Spearman correlations (RQ2, exploratory)
Outcome A = how often confidential information is shared (Q11: never=1, rarely=2, sometimes=3; "Not sure" excluded, n = 13).
Outcome B = number of sensitive information types shared (0-4: work source code, database structures, error messages/logs, customer-related; n = 14).

| Condition | A: rho (p), n = 13 | B: rho (p), n = 14 |
|---|---|---|
| Clear rules (Q14) | -0.47 (.102) | 0.09 (.750) |
| Know which tools are allowed (Q15) | **-0.70 (.008)** | 0.01 (.964) |
| Suitable tools provided (Q16) | -0.52 (.065) | 0.18 (.532) |
| Access difficult (Q17) | -0.16 (.600) | 0.00 (.987) |
| Workload pressure (Q18) | -0.32 (.294) | 0.01 (.971) |

Reading: only "knowing which tools are allowed" vs. sharing confidential information reaches p < .05
(Kendall's tau-b check: -0.63, p = .015). With 10 tests, a Bonferroni threshold would be p < .005, so this
result does not survive correction. Nobody chose "often" or "always" on Q11 (restricted range, many ties).
Associations are cross-sectional and cannot show cause.
