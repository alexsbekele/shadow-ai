# Analysis log (decisions, in order)

1. Raw export: 16 form submissions (Excel export archived at `data/raw/survey/google-forms-export.xlsx`, containing no names, emails, or employer identifiers; local CSV working copy `data/survey_raw_DO_NOT_COMMIT.csv` kept gitignored).
2. Excluded 2 submissions with consent = "No". Analyzed n = 14.
3. Anonymized: removed Timestamp and consent columns, added IDs R01-R14 -> `data/processed/survey/survey_clean.csv`.
4. Q4 has one blank (R03); Q21 (optional open-ended) has no responses.
5. Frequencies and percentages for single-choice items; multi-select items split on ";".
6. Recoded: agreement scales 1-5; frequency scale never=1, rarely=2, sometimes=3 (no "often/always" occurred); "Not sure" = missing.
7. Sensitive-information index = count of 4 types (work source code, database structures, error messages/logs, customer-related), range 0-4.
8. Spearman's rho for 5 workplace conditions x 2 outcomes (10 tests). Kendall's tau-b as a robustness check for the one p < .05 result.
9. No regression: n = 14 is too small. No correction for multiple tests, reported as exploratory.
10. Cross-check: of the 4 respondents who said they never share confidential information, 3 (R01, R10, R12) still reported sharing work source code or database structures. "Confidential" was probably read narrowly.
11. Interviews coded with `interview_codebook.md`; themes in `interview_coding_matrix.md`; integration in `joint_display.md`.
12. Not measured: perceived productivity benefits (IV4 in the proposal).
