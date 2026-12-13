# Data Dictionary

This document explains the variables and structure of the datasets collected for the Shadow AI research project. 

## 1. Survey Dataset (`processed/survey/survey_cleaned.csv`)
This dataset contains anonymized responses from software developers. The `respondent_id` (R01, R02, etc.) is used instead of names to ensure anonymity.

| Column Name | Question | Data Type / Values |
| :--- | :--- | :--- |
| `respondent_id` | Anonymized Participant ID | R01, R02, etc. |
| `Q2` | Current role | Software developer, QA, DevOps, Other |
| `Q3` | Years of experience | <6 mos, 6 mos-1 yr, 1-2 yrs, 3-5 yrs, 5+ yrs |
| `Q4` | Organization type | Software company, IT dept, Fintech, Other |
| `Q5` | Uses AI for work? | Yes / No |
| `Q6` | Which tools used (Multiple choice) | AI chat tools, coding assistants, IDE plugins |
| `Q7` | Main uses of AI (Multiple choice) | Writing code, Debugging, Testing, etc. |
| `Q8` | Are tools approved? | All approved, Some approved, None, Not sure |
| `Q9` | Frequency of unapproved use | Never, Occasionally, Sometimes, Often, Always |
| `Q10` | Info usually shared (Multiple choice)| Coding questions, Source code, DB structures, Logs, PII |
| `Q11` | Frequency sharing confidential info | Never, Rarely, Sometimes, Often, Always |
| `Q12` | Frequency removing identifying info | Never, Rarely, Sometimes, Often, Always |
| `Q13` | Main access method | Website, AI assistant in code editor, Command tool |
| `Q14-Q18`| Likert scale questions (Agreement) | 1 = Strongly Disagree to 5 = Strongly Agree |
| `Q19` | Concern level | Not at all, Slightly, Moderately, Very concerned |
| `Q20` | Action before using AI code | Review & test, Test only, Use without checking |

## 2. Interview Dataset (`processed/interviews/`)
This dataset contains anonymized notes from interviews with IT managers and team leads. 
*   **P01:** Senior Engineering Lead (Fintech Startup)
*   **P02:** IT Security Manager (Software Services)
*   **P03:** IT Manager (Commercial Bank)
*   *Note: All names and specific company names were removed to protect participant confidentiality.*
