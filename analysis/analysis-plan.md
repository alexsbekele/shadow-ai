# Data Analysis Plan (Planned vs. Implemented)
 
> **Status: IMPLEMENTED (December 13, 2026).**
> This document keeps the analysis plan from the approved proposal and records what was actually done with the
> collected data. Where the plan and the data differ, a numbered **DECLARATION** explains the difference.
> Sources: approved research proposal, research implementation plan, the questionnaire as deployed (Google Form,
> items 1-21), the interview guide as used (7 questions), `data/processed/survey/survey_clean.csv`, and the three interview notes (P01-P03).
> Quantitative analysis was run in **Python** (pandas, scipy) with `analysis/survey_analysis.py`.
 
## Overview
 
| Item | Planned | Actual |
|---|---|---|
| Developer survey | n = 25-35, 3-5 organizations | 16 submissions, 2 declined consent, **n = 14** analyzed |
| Management interviews | n = 4-6, 20-30 minutes | **n = 3** (fintech startup, software services company, commercial bank), December 8, 10, 11, 2026 |
| Design | Descriptive mixed methods, concurrent, integrated in a comparison table | Same |
 
## Declarations (deviations from the plan)
 
| # | Declaration |
|---|---|
| D1 | **Sample size.** The survey has n = 14 (planned 25-35) and the interviews n = 3 (planned 4-6). All results are exploratory. The number of distinct organizations is not known because the survey is anonymous and records only organization type (Q4, 13 answers). |
| D2 | **Item codes.** The deployed questionnaire numbers items 1-21. The plan's codes (Q0, S1-S5, B-H) belong to the earlier draft. The mapping is in the variable map below. |
| D3 | **No eligibility screen.** The deployed form had no eligibility items (plan S1-S3) and the minimum-experience cutoff was not applied. Every respondent who consented was analyzed. 8 of 14 (57.1%) have under one year of experience, 4 have under six months. |
| D4 | **Items not collected:** team size (S5), reasons for unapproved use (B4), highest project-access level and web-chat vs. IDE/CLI frequency (C1-C3), credentials/API keys as an information type (D5), payment-barrier item (F5), and the productivity-benefit items (G4-G6). **RQ2 therefore covers three of the four planned workplace factors; perceived productivity benefits were not measured.** |
| D5 | **No composite scores or Cronbach's alpha.** The deployed form uses single items for each construct, so subscale reliability cannot be computed. Single items are analyzed directly. |
| D6 | **Outcome variable.** Instead of a D2-D5 composite, two outcomes were used: Q11 (how often confidential information is shared, ordinal) and a 0-4 count of sensitive information types in Q10. |
| D7 | **No group comparisons.** Mann-Whitney U and Kruskal-Wallis tests were not run because subgroups (organization type, approval status) are too small with n = 14. |
| D8 | **Interview guide.** Seven core questions were used (rather than the ten-question v0.1 draft), without the separate `[Local probe]` regulatory sub-probes from the Markdown draft. Verbal pilot clarifications (Q3 monitoring probe; Q4 local PII examples) were applied per the December 10 pilot (`pilot-study/pilot-study-summary.md`). Regulations were mentioned unprompted by P02 (Proclamation No. 1321/2024) and P03 (National Bank of Ethiopia directives). Proclamation No. 1426/2026 was not mentioned. |
| D9 | **Interview data format.** Data are interviewer notes, not audio or verbatim transcripts, so there was no audio-deletion step. Participants are coded P01-P03 (plan: MGR-01..). No secondary company IT/security documents (DOC-01..) were collected. |
| D10 | **Anonymization.** The Timestamp and consent columns were removed and respondents were coded R01-R14 (plan: DEV-01..). |
| D11 | **Skip logic.** The form had no skip logic, so there are no structural skips. The only blank among consenting respondents is Q4 (one respondent). Q21 (optional open-ended) received no responses. |
| D12 | **Multiple testing.** Ten Spearman tests were run with no correction. Results are exploratory. |
| D13 | **References.** Links to local-only files and absolute computer paths were removed so the document works for anyone who opens the repository. |
| D14 | **AI assistance.** Generative AI helped with the analysis script, tables, coding suggestions, and wording. The group checked the outputs against `data/processed/survey/survey_clean.csv` and the interview notes. |
 
## Variable map: plan codes to deployed items
 
| Planned | Meaning | Deployed item | Note |
|---|---|---|---|
| Q0 | Consent | Q1 | 14 Yes, 2 No |
| S1-S3 | Eligibility | none (Q3 = experience) | D3 |
| S2 | Organization type | Q4 | 13 valid |
| S3 | Experience | Q3 | Categories |
| S4 | Role | Q2 | |
| S5 | Team size | none | D4 |
| B1 | Usage frequency | Q5 (yes/no) | All 14 yes |
| B2 | Tool types | Q6 | Select all |
| B3 | Approval status | Q8 | |
| B4 | Reasons | none | D4 |
| (new) | Unapproved-use frequency | Q9 | |
| C1-C3 | Project access | Q13 (main access mode), Q6 (plugins) | Proxy only, D4 |
| D1 | General coding questions | Q10 option | |
| D2 / D3 | Source code / database schemas | Q10 options | |
| D4 | Logs with customer data | Q10 "error messages or logs" and "customer-related information" | Two separate options |
| D5 | Credentials | none | D4 |
| (new) | Frequency of sharing confidential information | Q11 | |
| H3 | Removing identifiers | Q12 | |
| H4-H6 | Code review habits | Q20 | |
| E1-E4 | Policy clarity and awareness | Q14, Q15 | Single items |
| F1-F4 | Access to approved tools | Q16, Q17 | Single items |
| G1-G3 | Workload pressure | Q18 | Single item |
| G4-G6 | Productivity benefits | none | D4 |
| H1-H2 | Risk perception | Q19 | |
 
## 1. Data Preparation and Anonymization
 
* **Research questions:** RQ1, RQ2, RQ3.
* **What was done:**
  1. Raw Google Form export: 16 submissions. The 2 with Q1 = "No" were excluded (n = 14). The raw Excel export (containing no names, emails, or employer identifiers) is archived at `data/raw/survey/google-forms-export.xlsx`; the converted local CSV working copy (`data/survey_raw_DO_NOT_COMMIT.csv`) used by `survey_analysis.py` is excluded from Git via `.gitignore`.
  2. No eligibility screening was available (D3). No names, emails, employer names, credentials, or source code are in the data.
  3. Timestamp and consent columns were removed and respondents coded R01-R14 (D10), producing `data/processed/survey/survey_clean.csv`.
  4. Agreement items were coded 1-5. Frequency items were coded never = 1, rarely = 2, sometimes = 3 (no "often" or "always" answers occurred on Q11). "Not sure" was treated as missing. Multi-select items were split on ";" (D5, D11).
  5. Interview notes were coded P01-P03 and kept at role and sector level only (D9).
* **Output:** `data/processed/survey/survey_clean.csv`, `analysis/analysis_log.md`.
 
## 2. Descriptive Statistics (RQ1, developer-side RQ3)
 
* **Procedure:** counts and percentages for all items. Means and SDs were not the focus because items are single ordinal items and n = 14.
* **Key results (n = 14):** all 14 use AI tools; 10 (71.4%) report some unapproved use (3 unsure); only 3 (21.4%) say all tools are approved; 7 (50.0%) share work source code and 7 (50.0%) database structures, 10 (71.4%) share error messages or logs, 3 (21.4%) customer-related information; 6 (42.9%) mainly use an editor assistant and 3 (21.4%) a tool that can run commands; 10 (71.4%) review and test AI-generated code.
* **Output:** `analysis/results_frequencies.csv`, `analysis/results_multiselect.csv`, `analysis/results_tables.md` (Tables 1-3).
 
## 3. Spearman Rank Correlation (RQ2)
 
* **Predictors (single items):** Q14 clear rules, Q15 know which tools are allowed, Q16 suitable tools provided, Q17 access difficult, Q18 workload pressure (D4: no productivity items).
* **Outcomes:** Q11 sharing confidential information (n = 13 after removing "Not sure") and the 0-4 sensitive-type count (n = 14) (D6).
* **Procedure:** Spearman's rho with two-tailed p-values, pairwise deletion, valid n reported (D7, D12). Kendall's tau-b was used as a robustness check for the one result below .05.
* **Results:** only Q15 vs. Q11 reached p < .05 (rho = -0.70, p = .008, n = 13; tau-b = -0.63, p = .015). Q14 (rho = -0.47, p = .102) and Q16 (rho = -0.52, p = .065) lean the same way but are not significant. Q17 and Q18 are not significant. No condition correlates with the sensitive-type count (|rho| <= 0.18). With ten tests, the one significant result would not survive a Bonferroni correction (p < .005).
* **Output:** `analysis/results_spearman.csv`, `analysis/results_tables.md` (Table 4).
 
## 4. Thematic Analysis (RQ3)
 
* **Procedure:** deductive coding around the four proposal themes, with inductive codes added (`interview_codebook.md`). Mapping of the 7 interview questions: policy clarity (Q1); tool access and payment barriers (Q2, Q3); perceived risks (Q4, Q5, Q6); current safeguards (Q5, Q6, Q7). See D8, D9.
* **Results:** seven themes, each present in all three interviews: policy clarity varies by sector; approved-tool access gap; pressure drives workarounds; outbound risk handled mostly through trust; verification is not AI-specific; blind spots on personal devices and local extensions; gap between expectation and practice.
* **Output:** `analysis/interview_codebook.md`, `analysis/interview_coding_matrix.md`.
 
## 5. Quantitative and Qualitative Integration
 
* **Procedure:** a joint display organized by RQ, comparing developer results with manager themes and classifying each row as convergence, divergence, or visibility gap.
* **Results:** convergence on unapproved use, access barriers, work pressure, and sensitive-information risk. Divergence on policy clarity (an emailed policy vs. 28.6% of developers agreeing rules are clear). Visibility gap on tool autonomy (managers describe web chat only or blocked plugins, while 42.9% of developers mainly use an editor assistant and 21.4% a tool that runs commands).
* **Output:** `analysis/joint_display.md`.
 
## 6. Missing-Data Handling
 
* No imputation. Available-case (pairwise) analysis with valid n reported.
* Sample flow: 16 submissions, 2 non-consenting excluded, 14 analyzed. Q4: 1 blank (13 valid). Q11: 1 "Not sure" treated as missing in correlations (13 valid). Q21: no responses. No structural skips (D11).
 
## 7. Limitations and Interpretation Precautions
 
1. Small, non-probability sample (n = 14 and 3 interviews): descriptive of participants only (D1).
2. No eligibility screen: 8 of 14 respondents have under one year of experience (D3).
3. Self-report and social-desirability bias. Three of the four respondents who said they never share confidential information still reported sharing work source code or database structures, suggesting "confidential" was read narrowly.
4. Associations are cross-sectional and not causal. Q11 has no "often" or "always" answers (restricted range). Ten tests, no correction (D12).
5. Anonymity prevents linking developers to managers; comparisons are at the pattern level.
6. Single-item measures, no reliability estimates, and no productivity-benefit measure (D4, D5).
7. Interview data are notes from one interviewer for three managers, so themes are indicative, not saturated (D9).
8. No source code, logs, or credentials were collected; conclusions address behavior and governance, not forensic security.
 
## 8. Analysis Files
 
| File | Purpose |
|---|---|
| `survey_analysis.py` | Cleaning, frequencies, Spearman |
| `results_frequencies.csv`, `results_multiselect.csv`, `results_spearman.csv` | Script outputs |
| `results_tables.md` | Tables 1-4 for the report |
| `interview_codebook.md`, `interview_coding_matrix.md` | Thematic analysis |
| `joint_display.md` | Integration table |
| `analysis_log.md` | Decision log |
| `README.md` | File guide and rerun steps |

 
