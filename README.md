# Shadow AI in Software Development: Organizational Governance and Developer Workarounds in Addis Ababa

**Design:** Concurrent Descriptive Mixed-Methods Study · **Setting:** Addis Ababa, Ethiopia · **Submitted:** December 13, 2026

This study investigates how software developers in Addis Ababa use unapproved AI coding tools (**"Shadow AI"**), how workplace factors relate to sharing sensitive work information with those tools, and how developer practices compare with management accounts of AI governance, security risks, and safeguards.

---

## Quick Links for Instructor Review

| Deliverable | File | Notes |
| :--- | :--- | :--- |
| **Final Research Report** | [`report/Shadow_AI_Final_Report_Revised.pdf`](report/Shadow_AI_Final_Report_Revised.pdf) | Complete A4 report with APA 7th references |
| **Presentation Slides** | [`presentation/Shadow-AI-in-Software-Development.pptx`](presentation/Shadow-AI-in-Software-Development.pptx) | Final defense presentation deck |
| **Group Contribution Statement** | [`report/group-contribution-statement.md`](report/group-contribution-statement.md) | Individual member responsibilities & sign-off |
| **AI Usage Declaration** | [`report/ai-usage-declaration.md`](report/ai-usage-declaration.md) | Scope of generative AI assistance & verification |
| **Approved Proposal** | [`proposal/Shadow_AI_Approved_Proposal.pdf`](proposal/Shadow_AI_Approved_Proposal.pdf) | Authoritative baseline methodology |
| **Research Instruments** | [`instruments/questionnaire/developer-questionnaire.md`](instruments/questionnaire/developer-questionnaire.md) ([PDF](instruments/questionnaire/developer-questionnaire2.pdf)) · [`instruments/interview-guide/management-interview-guide.md`](instruments/interview-guide/management-interview-guide.md) ([PDF](instruments/interview-guide/management-interview-guide.pdf)) | 21-item developer survey & 7-question interview guide |
| **Mixed-Methods Integration** | [`analysis/joint_display.md`](analysis/joint_display.md) | Side-by-side RQ1–RQ3 convergence & divergence table |
| **Cleaned Dataset** | [`data/processed/survey/survey_clean.csv`](data/processed/survey/survey_clean.csv) | Anonymized developer survey (`n = 14`) |

---

## Study Overview & Key Findings

Grounded in Shadow IT literature, Alter's (2014) Theory of Workarounds, and Ethiopian data/cybersecurity regulations (*Personal Data Protection Proclamation No. 1321/2024*, *Critical Infrastructure Cybersecurity Protection Proclamation No. 1426/2026*, and *NBE Directive No. SBB/83/2022*), the study pairs an anonymous developer survey (`n = 14`) with semi-structured management interviews (`n = 3`).

| Research Question | Focus | Key Findings |
| :--- | :--- | :--- |
| **RQ1** | Unapproved AI tool usage, data sensitivity, and project access | **71.4%** of developers report unapproved AI use (and **21.4%** are unsure). Sensitive sharing is common (**71.4%** logs, **50.0%** source code, **50.0%** database structures, **21.4%** customer data), and **64.3%** use editor assistants or command-running tools—creating a **visibility gap** with managers who assume web-chat-only use or blocked plugins. |
| **RQ2** | Workplace factors vs. sensitive information sharing | **50.0%** find approved tool access difficult (aligned with manager reports of FX/payment limits and procurement delays), and **64.3%** report workload pressure encourages AI use. Knowing which tools are allowed correlates negatively with sharing confidential information (*rho* = -0.70, *p* = .008, exploratory). |
| **RQ3** | Developer practices vs. management governance, risks, and safeguards | **Divergence on policy clarity:** only **28.6%** of developers agree rules are clear (**35.7%** disagree), whereas management approaches range from informal guidance (`P01`) to an emailed policy (`P02`) and a strict ban (`P03`). While **71.4%** of developers review and test AI-assisted code, managers rely on standard PR reviews or SAST/DAST without AI-specific reviewer training or scanners (`P01`–`P03`). |

---

## Group Members and Roles

| Member | Student ID | Team & Core Responsibilities |
| :--- | :--- | :--- |
| **Leul Mesfin** | `UGR/9714/17` | **Team 1 — Research Design, Interpretation & Final Reporting:** Repository structure, approved proposal documentation, pilot protocol, APA 7th bibliography, mixed-methods interpretation, final report, and presentation slides. |
| **Israel Tesfaye** | `UGR/2424/17` | **Team 1 — Research Design, Interpretation & Final Reporting:** Research design alignment, quantitative/qualitative interpretation around RQ1–RQ3, and final report co-authoring and editing. |
| **Nuhamin Tsige** | `UGR/5190/17` | **Team 2 — Data Analysis & Mixed-Methods Integration:** Mixed-methods analysis plan, survey cleaning and anonymization, Python statistical script (`survey_analysis.py`), thematic coding, and RQ1–RQ3 joint display. |
| **Tigist Eshete** | `UGR/0427/17` | **Team 2 — Instrument Development & Adaptation:** Developer questionnaire, management interview guide, Google Forms setup, and literature source-adaptation documentation. |
| **Merga Bekele** | `UGR/7730/17` | **Team 3 — Pilot Testing & Data Collection:** Meeting notes, management interview guide pilot study, survey and interview data collection, dataset documentation, and raw/anonymized record organization. |

---

## Repository Structure

```text
shadow-ai/
├── proposal/           # Approved research proposal (PDF) and implementation plan (MD & PDF)
├── instruments/        # Final developer questionnaire (21 items), management interview guide (7 questions), and source adaptations
├── pilot-study/        # Pilot protocol, feedback checklist, pilot summary (Dec 10, 2026), and revision log
├── data/               # Data dictionary, raw Google Forms export, anonymized interview notes (PO1–PO3), and cleaned survey CSV
├── analysis/           # Analysis plan, Python analysis script, CSV outputs, report tables, codebook, coding matrix, and joint display
├── report/             # Final research report (PDF), group contribution statement, and AI usage declaration
├── presentation/       # Final presentation slides (PPTX)
├── meeting-notes/      # Team execution planning meeting notes
└── references/         # APA 7th edition reference list (references.md) and BibTeX database (references.bib)
```

---

## Datasets and Software Used

### Datasets
* **Developer Survey (`data/processed/survey/survey_clean.csv`):** Anonymized responses (`R01`–`R14`, `n = 14` consenting respondents out of 16 Google Forms submissions; 2 non-consenting submissions excluded). Timestamps and consent columns were removed. The raw export is archived in [`data/raw/survey/google-forms-export.xlsx`](data/raw/survey/google-forms-export.xlsx) and contains no names, emails, or employer identifiers.
* **Management Interviews (`data/raw/interviews/PO1.pdf`–`PO3.pdf`):** Anonymized interviewer notes from `n = 3` technology leaders across a fintech startup (`P01`, Dec 8, 2026), commercial bank (`P03`, Dec 10, 2026), and software services firm (`P02`, Dec 11, 2026); filenames use `PO1`–`PO3` while participant IDs are coded `P01`–`P03`. No audio recordings or secondary company policy documents were collected.
* **Variable Definitions:** Documented in [`data/data-dictionary.md`](data/data-dictionary.md).

### Software
* **Google Forms:** Online survey administration.
* **Python 3** (`pandas`, `scipy`): Survey cleaning, descriptive frequencies, multi-select parsing, and exploratory Spearman rank correlations via [`analysis/survey_analysis.py`](analysis/survey_analysis.py).
* **Microsoft PowerPoint / Word / LaTeX / PDF tools:** Slide deck and final report preparation.

---

## Reproducing the Quantitative Analysis

1. Ensure Python 3 is installed with `pandas` and `scipy`:
   ```bash
   pip install pandas scipy
   ```
2. Export a semicolon-delimited raw CSV from `data/raw/survey/google-forms-export.xlsx` (ensuring multi-select values in `Q6`, `Q7`, and `Q10` use `;` rather than `, `) and place it at `data/survey_raw_DO_NOT_COMMIT.csv` (gitignored to protect local raw exports). Note that `survey_clean.csv` and `results_*.csv` are already generated and up to date.
3. Run the analysis script from the repository root:
   ```bash
   python analysis/survey_analysis.py data/survey_raw_DO_NOT_COMMIT.csv
   ```
4. The script regenerates:
   * `data/processed/survey/survey_clean.csv`
   * `analysis/results_frequencies.csv`
   * `analysis/results_multiselect.csv`
   * `analysis/results_spearman.csv`

---

## Methodological Transparency & Limitations

* **Exploratory Sample Sizes:** Achieved `n = 14` consenting survey respondents (target: 25–35) and `n = 3` management interviews (target: 4–6). All inferential statistics are reported as exploratory.
* **Deployed Form Deviations:** As documented in [`analysis/analysis-plan.md`](analysis/analysis-plan.md), the deployed Google Form omitted the automated experience eligibility filter (4 of 14 respondents had `< 6 months` experience) and omitted the planned perceived-productivity-benefits items (testing three of four planned workplace factors in RQ2).
* **Pilot Scope:** The Management Interview Guide was formally pilot-tested with 3 senior software engineering students on December 10, 2026 ([`pilot-study/pilot-study-summary.md`](pilot-study/pilot-study-summary.md)), though individual session checklists were not archived (`pilot-study/feedback-checklist.md` remains a blank template); the Developer Questionnaire was not formally piloted prior to deployment.
* **Uncollected Secondary Documents:** Although the approved proposal allowed for collecting non-confidential company IT or security guidelines where available, none were obtained during data collection.
