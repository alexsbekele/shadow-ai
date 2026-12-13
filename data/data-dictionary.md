# Data Dictionary

This document explains the variables and structure of the datasets collected for the Shadow AI research project.

## 1. Survey Dataset (`data/processed/survey/survey_clean.csv`)
This dataset contains anonymized responses (`n = 14` consenting respondents out of 16 submissions) from software practitioners. The `respondent_id` (`R01`–`R14`) replaces timestamps and consent columns to preserve anonymity. The raw Google Forms export (16 submissions, containing no names, emails, or employer identifiers) is archived at `data/raw/survey/google-forms-export.xlsx`. Multi-select items (`Q6`, `Q7`, `Q10`) are semicolon-delimited (`;`) in `survey_clean.csv` (comma-space delimited in the raw `.xlsx` export).

| Column Name | Question | Data Type / Observed & Expected Values |
| :--- | :--- | :--- |
| `respondent_id` | Anonymized Participant ID | `R01`–`R14` |
| `Q2` | Current role | Software developer/engineer, QA/test engineer, DevOps engineer, Other technical role |
| `Q3` | Years of experience | Less than 6 months, 6 months–1 year, 1–2 years, 3–5 years, More than 5 years |
| `Q4` | Organization type | Software company, Fintech, IT department, Other, Prefer not to say *(1 blank: R03)* |
| `Q5` | Uses AI for work? | Yes / No *(all 14 consenting respondents answered Yes)* |
| `Q6` | Which tools used (select all) | AI chat tools, AI coding assistants, IDE/editor plugins, Other, I do not use AI tools *(0 selections)* |
| `Q7` | Main uses of AI (select all) | Writing code, Debugging, Explaining code *(spelled `Explaning code` in deployed form/CSV)*, Testing, Documentation, Other |
| `Q8` | Are tools approved? | All are approved, Some are approved, None are approved, I am not sure, I do not use AI tools *(0 selections)* |
| `Q9` | Frequency of unapproved use | Never, Occasionally, Sometimes, Often, Not sure *(deployed form had no `Always` option)* |
| `Q10` | Info usually shared (select all) | General coding questions, Sample code, Work-related source code, Database structures, Error messages or logs, Customer-related information, I do not share work information *(0 selections)* |
| `Q11` | Frequency sharing confidential info | Never, Rarely, Sometimes, Often, Always, Not sure |
| `Q12` | Frequency removing identifying info | Never, Rarely, Sometimes, Often, Always, Not sure |
| `Q13` | Main access method | Website or browser, AI assistant in a code editor, Plugin with access to project files, Tool that can run commands or perform actions, Not sure, I do not use AI tools *(0 selections)* |
| `Q14–Q18` | Workplace conditions (5-point Likert) | Strongly disagree, Disagree, Neutral, Agree, Strongly agree *(case varies in raw/clean CSV, normalized to 1–5 in analysis)* |
| `Q19` | Concern level | Not concerned, Slightly concerned, Moderately concerned, Very concerned, Extremely concerned |
| `Q20` | Action before using AI code | Review it, Test it, Review it and test it, Use it without checking, I do not use AI-generated code |
| `Q21` | Open recommendations (optional) | Free text *(0 responses)* |

## 2. Interview Dataset (`data/raw/interviews/`)
This dataset contains anonymized interviewer notes (`PO1.pdf`–`PO3.pdf`; filenames use `PO` with letter `O`) from semi-structured interviews with technology leaders (coded `P01`–`P03` with digit `0` in `analysis/interview_codebook.md` and `analysis/interview_coding_matrix.md`):
* **P01 (`PO1.pdf`):** Senior Engineering Lead, Local Fintech Startup (December 8, 2026)
* **P02 (`PO2.pdf`):** IT Security Manager, Mid-sized Software Services Company (December 11, 2026)
* **P03 (`PO3.pdf`):** IT Manager, Digital Division of a Commercial Bank (December 10, 2026)
* *Note: All personal names and specific organization names were omitted to protect participant confidentiality.*
