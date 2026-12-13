# /analysis

| File | What it is |
|---|---|
| `survey_analysis.py` | Script: cleaning, frequencies, Spearman |
| `results_frequencies.csv`, `results_multiselect.csv`, `results_spearman.csv` | Script outputs |
| `results_tables.md` | Report-ready Tables 1-4 |
| `interview_codebook.md` | Codes and definitions |
| `interview_coding_matrix.md` | Themes by participant |
| `joint_display.md` | Mixed-methods integration |
| `analysis_log.md` | Decisions and limits |

Reproduce: `pip install pandas scipy`, export the semicolon-delimited Google Forms CSV from `data/raw/survey/google-forms-export.xlsx` (converting `, ` multi-select separators in `Q6`, `Q7`, `Q10` to `;`) to `data/survey_raw_DO_NOT_COMMIT.csv` (kept local; see `.gitignore`), then run `python analysis/survey_analysis.py data/survey_raw_DO_NOT_COMMIT.csv` from the repo root. All output files (`survey_clean.csv` and `results_*.csv`) are already generated and up to date.


