# Shadow AI in Software Development: Organizational Governance and Developer Workarounds in Addis Ababa

A concurrent descriptive mixed-methods study investigating how software developers in Addis Ababa use unapproved AI coding tools ("Shadow AI"), how workplace factors relate to sensitive information sharing, and how developer practices compare with management accounts of AI governance, risks, and safeguards.

---

## Group Members and Roles

| Member | Student ID | Role & Responsibilities |
| :--- | :--- | :--- |
| **Leul Mesfin** | `UGR/9714/17` | **Team 1 — Research Design, Interpretation & Final Reporting:** Repository structure, approved proposal documentation, pilot protocol, APA 7th bibliography, mixed-methods interpretation, final report, and presentation slides. |
| **Israel Tesfaye** | `UGR/2424/17` | **Team 1 — Research Design, Interpretation & Final Reporting:** Research design alignment, quantitative/qualitative interpretation around RQ1–RQ3, and final report co-authoring and editing. |
| **Nuhamin Tsige** | `UGR/5190/17` | **Team 2 — Data Analysis & Mixed-Methods Integration:** Mixed-methods analysis plan, survey data cleaning and anonymization, Python statistical script (`survey_analysis.py`), thematic coding, and RQ1–RQ3 joint display. |
| **Tigist Eshete** | `UGR/0427/17` | **Team 2 — Instrument Development & Adaptation:** Developer questionnaire, management interview guide, Google Forms setup, and instrument source-adaptation documentation. |
| **Merga Bekele** | `UGR/7730/17` | **Team 3 — Pilot Testing & Data Collection:** Meeting notes, management interview guide pilot study, survey and interview data collection, dataset documentation, and raw/anonymized record organization. |

---

## Repository Structure

```text
shadow-ai/
├── proposal/           # Approved research proposal (PDF) and implementation plan
├── instruments/        # Final developer questionnaire (21 items), management interview guide (7 questions), and source adaptations
├── pilot-study/        # Pilot protocol, feedback checklist, pilot study summary (Dec 10, 2026), and revision log
├── data/               # Data dictionary, raw Google Forms export & anonymized interview notes (PO1–PO3), and cleaned survey CSV
├── analysis/           # Analysis plan, Python analysis script, CSV outputs, report tables, codebook, coding matrix, and joint display
├── report/             # Final research report (PDF), group contribution statement, and AI usage declaration
├── presentation/       # Final presentation slides (PPTX)
├── meeting-notes/      # Team execution planning meeting notes
└── references/         # APA 7th edition reference list (references.md) and BibTeX database (references.bib)
```

---

## Key Deliverables

* **Final Research Report:** [report/Shadow_AI_Final_Research_Report.pdf](report/Shadow_AI_Final_Research_Report.pdf)
* **Presentation Slides:** [presentation/Shadow-AI-in-Software-Development.pptx](presentation/Shadow-AI-in-Software-Development.pptx)
* **Group Contribution Statement:** [report/group-contribution-statement.md](report/group-contribution-statement.md)
* **AI Usage Declaration:** [report/ai-usage-declaration.md](report/ai-usage-declaration.md)
* **Approved Proposal:** [proposal/Shadow_AI_Approved_Proposal.pdf](proposal/Shadow_AI_Approved_Proposal.pdf)
* **Research Instruments:** [instruments/questionnaire/developer-questionnaire.md](instruments/questionnaire/developer-questionnaire.md) and [instruments/interview-guide/management-interview-guide.md](instruments/interview-guide/management-interview-guide.md)

---

## Datasets and Software Used

### Datasets
* **Developer Survey (`data/processed/survey/survey_clean.csv`):** Anonymized responses (`R01`–`R14`, `n = 14` consenting respondents out of 16 Google Forms submissions; 2 non-consenting submissions excluded). Timestamps and consent columns were removed. Raw Google Forms export is archived in `data/raw/survey/google-forms-export.xlsx` (contains no names, emails, or employer identifiers).
* **Management Interviews (`data/raw/interviews/PO1.pdf`–`PO3.pdf`):** Anonymized interviewer notes from `n = 3` technology leaders across a fintech startup (`P01`, Dec 8, 2026), software services firm (`P02`, Dec 11, 2026), and commercial bank (`P03`, Dec 10, 2026). No audio recordings or secondary company policy documents were collected.
* See [data/data-dictionary.md](data/data-dictionary.md) for variable definitions.

### Software
* **Google Forms:** Online survey administration.
* **Python 3** (`pandas`, `scipy`): Survey cleaning, descriptive frequencies, multi-select parsing, and exploratory Spearman rank correlations (`analysis/survey_analysis.py`).
* **Microsoft PowerPoint / Word / LaTeX / PDF tools:** Slide deck and report preparation.

---

## Reproducing the Quantitative Analysis

1. Ensure Python 3 is installed with `pandas` and `scipy`:
   ```bash
   pip install pandas scipy
   ```
2. Export the raw survey CSV from `data/raw/survey/google-forms-export.xlsx` (or place the raw Google Forms CSV export at `data/survey_raw_DO_NOT_COMMIT.csv`, which is gitignored).
3. Run the analysis script from the repository root:
   ```bash
   python analysis/survey_analysis.py data/survey_raw_DO_NOT_COMMIT.csv
   ```
4. Outputs generated:
   * `data/processed/survey/survey_clean.csv`
   * `analysis/results_frequencies.csv`
   * `analysis/results_multiselect.csv`
   * `analysis/results_spearman.csv`

---

## Methodological Notes and Limitations

* **Exploratory Sample Sizes:** Achieved `n = 14` consenting survey respondents (target: 25–35) and `n = 3` management interviews (target: 4–6).
* **Deployed Form Deviations:** As documented in [analysis/analysis-plan.md](analysis/analysis-plan.md), the deployed Google Form omitted the automated experience eligibility filter (4 of 14 respondents had `< 6 months` experience) and omitted the planned perceived-productivity-benefits items (testing three of four planned workplace factors in RQ2).
* **Pilot Scope:** The Management Interview Guide was formally pilot-tested with 3 senior software engineering students on December 10, 2026 ([pilot-study/pilot-study-summary.md](pilot-study/pilot-study-summary.md)); the Developer Questionnaire was not formally piloted prior to deployment.
