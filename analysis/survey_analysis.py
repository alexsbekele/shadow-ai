"""
Shadow AI survey analysis (RQ1 descriptives, RQ2 Spearman correlations).

Run from the repository root:
    python analysis/survey_analysis.py data/survey_raw_DO_NOT_COMMIT.csv

Inputs : raw Google Form export (CSV). Keep the raw file OUT of GitHub.
Outputs: data/processed/survey/survey_clean.csv  (anonymized, consent = Yes only)
         analysis/results_frequencies.csv      (single-choice and Likert items)
         analysis/results_multiselect.csv      (select-all-that-apply items)
         analysis/results_spearman.csv         (RQ2 correlations)
Requires: pandas, scipy   (pip install pandas scipy)
"""
import sys
import pandas as pd
from scipy.stats import spearmanr

RAW = sys.argv[1] if len(sys.argv) > 1 else "data/survey_raw_DO_NOT_COMMIT.csv"
raw = pd.read_csv(RAW)

# ---------------------------------------------------------------- 1. CLEAN
def q(n, frame):
    """Return the column that starts with '<n>. '."""
    hits = [c for c in frame.columns if c.startswith(f"{n}. ")]
    assert len(hits) == 1, f"Question {n}: found {hits}"
    return hits[0]

consent = raw[q(1, raw)].str.strip().str.lower()
print(f"Form submissions: {len(raw)} | Consent = No (excluded): {(consent == 'no').sum()}")
df = raw[consent == "yes"].reset_index(drop=True)
print(f"Analyzed respondents (consent = Yes): n = {len(df)}")

# Anonymize: drop timestamp and consent column, add respondent IDs
clean = df.drop(columns=[raw.columns[0], q(1, raw)])
clean.insert(0, "respondent_id", [f"R{i+1:02d}" for i in range(len(clean))])
clean.to_csv("data/processed/survey/survey_clean.csv", index=False)

# ------------------------------------------------- 2. FREQUENCIES (single)
single_items = [2, 3, 4, 5, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
rows = []
for n in single_items:
    c = q(n, df)
    valid = df[c].dropna()
    for resp, k in valid.value_counts().items():
        rows.append({"question": n, "item": c, "response": resp, "n": int(k),
                     "valid_n": len(valid), "percent": round(100 * k / len(valid), 1)})
pd.DataFrame(rows).to_csv("analysis/results_frequencies.csv", index=False)

# ---------------------------------------------- 3. MULTI-SELECT (; split)
rows = []
for n in [6, 7, 10]:
    c = q(n, df)
    valid = df[c].dropna()
    opts = valid.str.split(";").explode().str.strip()
    for resp, k in opts.value_counts().items():
        rows.append({"question": n, "item": c, "response": resp, "n": int(k),
                     "valid_n": len(valid), "percent": round(100 * k / len(valid), 1)})
pd.DataFrame(rows).to_csv("analysis/results_multiselect.csv", index=False)

# ---------------------------------------------------- 4. RECODE FOR RQ2
LIKERT = {"strongly disagree": 1, "disagree": 2, "neutral": 3, "agree": 4, "strongly agree": 5}
FREQ = {"never": 1, "rarely": 2, "occasionally": 2, "sometimes": 3, "often": 4, "always": 5}

def scale(n, mapping):
    # anything not in the mapping (e.g. "Not sure") becomes missing (NaN)
    return df[q(n, df)].astype(str).str.strip().str.lower().map(mapping)

v = pd.DataFrame({
    "policy_clarity":    scale(14, LIKERT),   # higher = clearer rules
    "know_allowed":      scale(15, LIKERT),
    "tools_suitable":    scale(16, LIKERT),
    "access_difficulty": scale(17, LIKERT),   # higher = harder access
    "workload_pressure": scale(18, LIKERT),
    "share_confidential": scale(11, FREQ),    # 1 never ... 5 always
})
info = df[q(10, df)].fillna("").str.lower()
sensitive = ["work-related source code", "database structures",
             "error messages or logs", "customer-related information"]
v["sensitive_types"] = sum(info.str.contains(k, regex=False).astype(int) for k in sensitive)

# ----------------------------------------------------------- 5. SPEARMAN
predictors = ["policy_clarity", "know_allowed", "tools_suitable",
              "access_difficulty", "workload_pressure"]
outcomes = ["share_confidential", "sensitive_types"]
out = []
for y in outcomes:
    for x in predictors:
        pair = v[[x, y]].dropna()
        rho, p = spearmanr(pair[x], pair[y])
        out.append({"predictor": x, "outcome": y, "n": len(pair),
                    "rho": round(float(rho), 2), "p_value": round(float(p), 3)})
res = pd.DataFrame(out)
res.to_csv("analysis/results_spearman.csv", index=False)
print("\nSPEARMAN (exploratory; 10 tests, no correction for multiple comparisons)")
print(res.to_string(index=False))
print("\nDV descriptives:")
print(v[["share_confidential", "sensitive_types"]].describe().round(2).to_string())
