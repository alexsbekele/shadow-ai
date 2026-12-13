# Planned Data Analysis Plan

> **Status: PLANNED (Pre-Data-Collection)**  
> All analytical procedures, variables, and expected outputs in this document are **planned** and based strictly on the approved research proposal ([Shadow_AI_Approved_Proposal.pdf](file:///c:/Users/lilpa/Documents/shadow-ai/proposal/Shadow_AI_Approved_Proposal.pdf)), the [research-implementation-plan.md](file:///c:/Users/lilpa/Documents/shadow-ai/proposal/research-implementation-plan.md), [.local/context/research-questions.md](file:///c:/Users/lilpa/Documents/shadow-ai/.local/context/research-questions.md), [.local/context/methodology-decisions.md](file:///c:/Users/lilpa/Documents/shadow-ai/.local/context/methodology-decisions.md), and the draft instruments ([developer-questionnaire.md](file:///c:/Users/lilpa/Documents/shadow-ai/instruments/developer-questionnaire.md) and [management-interview-guide.md](file:///c:/Users/lilpa/Documents/shadow-ai/instruments/management-interview-guide.md)). **No empirical data has been analyzed, and no datasets, correlations, statistical significance levels, or qualitative themes are reported here.**

---

## Overview of Planned Analytical Architecture

This study uses a **descriptive mixed-methods design** in which quantitative developer survey data (`n` = 25–35 across 3–5 organizations or tech teams in Addis Ababa) and qualitative management interview data (`n` = 4–6 team leads or IT managers, 20–30 minutes each) are collected concurrently, analyzed separately, and integrated in a side-by-side comparison table organized around **RQ1–RQ3**. Quantitative analysis will be executed in **Python**.

---

## 1. Data Preparation and Anonymization (Planned)

* **Research Question(s) Addressed:** Supports **RQ1, RQ2, and RQ3** (pre-analytical data integrity and ethical compliance).
* **Required Variables or Evidence:**
  * Raw exported developer questionnaire responses (`Q0`, `S1`–`S5`, `B1`–`B4`, `C1`–`C3`, `D1`–`D5`, `E1`–`E4`, `F1`–`F5`, `G1`–`G6`, `H1`–`H6`).
  * Raw management interview notes/audio recordings (`Q1`–`Q10`) and any shared non-confidential company IT/security guidelines.
* **Intended Analytical Procedure:**
  1. **Quantitative Screening & Eligibility Verification:**
     * Retain only records with explicit consent (`Q0 = Yes`) and verified eligibility (`S1 = Yes`, `S2` within target organization types, and `S3` meeting the minimum experience cutoff,  12 months `).
     * Document counts of screened-out or non-consenting submissions separately without including them in the analytical dataset.
  2. **Quantitative Anonymization & Data Minimization Check:**
     * Verify that no personal names, emails, IP addresses, employer names, credentials, or actual source code are present anywhere in the dataset.
     * Assign sequential anonymous identifiers (`DEV-01` through `DEV-N`).
  3. **Quantitative Coding & Skip-Logic Validation:**
     * Verify skip-logic consistency (e.g., respondents selecting `B1 = 1 (Never)` should have `B2–B4`, `C1–C3`, and `D1–D5` coded as structural skips/not applicable rather than `0` or missing).
     * Numeric-code 5-point Likert items (`1` to `5`) and inspect multi-item subscales (`D2–D5`, `E2–E4`, `F1–F4`, `G1–G3`, `G4–G6`, `H3–H5`) for item directionality (e.g., `F1` measures positive access to approved tools whereas `F2–F4` measure barriers/workarounds) and internal consistency (e.g., Cronbach's alpha) before finalizing composite scoring rules.
  4. **Qualitative Anonymization & Transcription:**
     * Assign sequential pseudonyms (`MGR-01` through `MGR-0N`) to interview participants and document identifiers (`DOC-01`, etc.) to any non-confidential IT guidelines.
     * Transcribe interviews into anonymized text, scrubbing any accidental mentions of personal names, company names, proprietary system names, or credentials. Delete raw audio recordings after anonymized transcription is verified.
* **Expected Output:**
  * A cleaned, anonymized quantitative dataset (`DEV-01`..`DEV-N`) with a documented codebook and finalized composite scoring rules.
  * A set of anonymized management interview transcripts/notes (`MGR-01`..`MGR-0N`) and cataloged secondary policy documents (if obtained).

---

## 2. Descriptive Statistics for RQ1 (and Developer-Side RQ3 Context) (Planned)

* **Research Question(s) Addressed:**
  * **RQ1 (Primary):** *"How do participating software developers in Addis Ababa use unapproved AI coding tools, particularly regarding the sensitivity of the information they share and the level of project access they give these tools?"*
  * **RQ3 (Developer-Side Context):** Summarizes developer policy awareness, risk perceptions, and informal prompt-cleaning habits for comparison with management accounts.
* **Required Variables or Evidence:**
  * **Sample Context:** `S2` (organization category), `S3` (experience level), `S4` (primary development role), `S5` (team size).
  * **AI Tool Usage & Approval Status:** `B1` (usage frequency), `B2` (tool types used), `B3` (official approval status), `B4` (reasons for unapproved use).
  * **Level of Tool Access:** `C1` (highest project access granted to unapproved tools), `C2` (web-based chat copy/paste frequency), `C3` (unapproved IDE plugin/CLI agent frequency).
  * **Information-Sharing Sensitivity:** `D1` (general coding syntax—baseline), `D2` (private source code/business logic), `D3` (database schemas/architecture), `D4` (production logs with customer details), `D5` (API keys/credentials).
  * **Developer Policy Awareness, Risks & Safety Habits (for RQ3):** `E1`–`E4` (policy existence & clarity), `H1`–`H2` (risk perceptions), `H3`–`H6` (informal prompt-cleaning and code-review habits).
* **Intended Analytical Procedure:**
  * Compute **frequencies and percentages** (`n`, `%`) for all categorical and multiple-response items (`S2`–`S5`, `B2`–`B4`, `C1`, `E1`, `F5`).
  * Compute **frequencies, percentages, means (`M`), and standard deviations (`SD`)** for all 5-point ordinal/Likert items (`B1`, `C2`–`C3`, `D1`–`D5`, `E2`–`E4`, `F1`–`F4`, `G1`–`G6`, `H1`–`H6`).
  * Contrast baseline general-syntax sharing (`D1`) against sensitive data-sharing items (`D2`–`D5`), and manual web-chat usage (`C2`) against automated IDE/CLI access (`C3`).
* **Expected Output:**
  * Sample profile table (`S2`–`S5`).
  * Summary tables of AI tool usage frequency, tool categories, approval status, and stated reasons for Shadow AI use (`B1`–`B4`).
  * Distribution of project access levels (`C1`–`C3`) and item-level descriptive profiles (`n`, `%`, `M`, `SD`) for information-sharing sensitivity (`D1`–`D5`), policy awareness (`E1`–`E4`), and informal safety habits (`H1`–`H6`).

---

## 3. Spearman Rank Correlation for RQ2 (Planned)

* **Research Question(s) Addressed:**
  * **RQ2:** *"How do workplace factors—such as AI policy clarity, access to approved AI tools, workload pressure, and perceived productivity benefits—relate to developers’ sharing of sensitive work information with unapproved AI tools?"*
* **Required Variables or Evidence:**
  * **Workplace Factors (Predictors):**
    1. *AI Policy Clarity:* `E2`–`E4` (with `E1` as categorical context).
    2. *Access to Approved AI Tools:* `F1`–`F4` (accounting for item directionality between `F1` and barrier items `F2`–`F4`; `F5` as categorical context).
    3. *Workload Pressure:* `G1`–`G3`.
    4. *Perceived Productivity Benefits:* `G4`–`G6`.
  * **Outcome Variable:**
    * *Sensitive Information-Sharing Habits:* `D2`–`D5` (composite score and/or individual sensitive-data items, analyzed separately from the `D1` general-syntax baseline).
* **Intended Analytical Procedure:**
  * **Pre-Test Operationalization:** Finalize composite scoring rules (e.g., subscale means/medians after reverse-coding any oppositely worded items and checking internal consistency) prior to running inferential tests.
  * **Primary Test:** Compute bivariate **Spearman’s rank-order correlation coefficients ($\rho$)** and two-tailed $p$-values between each of the four workplace factors and developers’ sensitive information-sharing habits (`D2`–`D5`). Spearman’s $\rho$ is selected per the approved proposal because Likert/ordinal items and a small sample (`n` = 25–35) do not assume normality or interval-level linearity.
  * **Conditional / Optional Group Comparisons:** Per the approved proposal (*"alongside simple group comparisons where appropriate"*), if subgroup sizes are sufficient, conduct non-parametric group comparisons (e.g., Mann-Whitney $U$ or Kruskal-Wallis tests across categories such as organization type `S2`, approval status `B3`, or policy existence `E1`). Exact grouping variables will be confirmed only if subgroup counts support meaningful comparison.
* **Expected Output:**
  * A Spearman rank correlation matrix reporting $\rho$, $p$-values, and pairwise valid `n` for all four workplace factors against sensitive information-sharing (`D2`–`D5`), plus any applicable non-parametric group comparison table if conducted.

---

## 4. Thematic Analysis Procedure for RQ3 (Planned)

* **Research Question(s) Addressed:**
  * **RQ3 (Primary):** *"How do developers’ self-reported Shadow AI practices compare with team leads’ and IT managers’ accounts of company AI rules, perceived security risks, and existing formal and informal safeguards?"*
  * **RQ1 & RQ2 (Contextualization):** Provides organizational context on perceived developer usage (`Q2`), policy clarity (`Q3`), and tool access/FX barriers (`Q4`).
* **Required Variables or Evidence:**
  * Anonymized transcripts/notes from `n` = 4–6 semi-structured management interviews (`Q1`–`Q10` in [management-interview-guide.md](file:///c:/Users/lilpa/Documents/shadow-ai/instruments/management-interview-guide.md)).
  * Non-confidential company IT or security guidelines (`DOC-01`..), where available, as secondary context.
* **Intended Analytical Procedure:**
  * Conduct **basic thematic analysis** structured deductively around the four themes specified in the approved proposal:
    1. **Policy clarity** (`Q3`, `Q3a`–`Q3c`): presence, specificity, and communication of AI guidelines.
    2. **Tool access and payment barriers** (`Q4`, `Q4a`–`Q4c`): provisioning of approved tools, internal procurement delays, budget limits, FX shortages, and international payment-card restrictions.
    3. **Perceived risks** (`Q5`–`Q7`): outgoing data-exposure risks (code, schemas, customer PII, credentials), incoming code vulnerabilities and agentic IDE risks, and regulatory compliance views (*Personal Data Protection Proclamation No. 1321/2024*, *Critical Infrastructure Cybersecurity Protection Proclamation No. 1426/2026*, and *NBE Directive No. SBB/83/2022*).
    4. **Current safeguards** (`Q8`–`Q9`): formal technical/administrative controls (e.g., DLP, proxy rules, code reviews, enterprise opt-outs) and management awareness/views of informal developer prompt-cleaning habits.
  * Steps: (1) read anonymized transcripts for familiarization; (2) code relevant text segments to the four primary themes while noting any recurring sub-patterns within each theme; (3) review any obtained non-confidential IT guidelines alongside Theme 1 and Theme 4; (4) synthesize findings with anonymized illustrative quotes (`MGR-01`, etc.).
* **Expected Output:**
  * A structured qualitative narrative and thematic summary table covering the four approved themes, supported by anonymized participant quotes and secondary policy context where available.

---

## 5. Quantitative and Qualitative Integration (Planned)

* **Research Question(s) Addressed:** **RQ1, RQ2, and RQ3** (with RQ3 directly comparing developer and management perspectives).
* **Required Variables or Evidence:**
  * Quantitative descriptive summaries (`B1`–`B4`, `C1`–`C3`, `D1`–`D5`, `E1`–`E4`, `F1`–`F5`, `H1`–`H6`) and Spearman correlation results (RQ2) from the developer survey (`n` = 25–35).
  * Qualitative thematic summaries across the four management themes (`Q2`–`Q9`) and any secondary policy documents.
* **Intended Analytical Procedure:**
  * Construct a **side-by-side joint display (summary table)** organized around **RQ1–RQ3**.
  * Juxtapose quantitative developer results against management interview themes for corresponding topics (e.g., tool usage & access levels; policy clarity `E1`–`E4` vs. `Q3`; FX/procurement barriers `F1`–`F5` vs. `Q4`; sensitive data sharing `D2`–`D5` vs. `Q5`; informal prompt-cleaning habits `H3`–`H6` vs. `Q9`).
  * Classify each comparison point into three meta-inference categories per the approved proposal:
    * **Agreement:** Developer data and management accounts align.
    * **Divergence:** Developer practices/perceptions conflict with management accounts.
    * **Visibility Gaps:** Developer Shadow AI practices or informal safeguards that management is unaware of (or vice versa).
* **Expected Output:**
  * A side-by-side RQ1–RQ3 mixed-methods integration table summarizing quantitative developer findings, qualitative management themes, and identified agreements, divergences, and visibility gaps.

---

## 6. Missing-Data Handling (Planned)

* **Research Question(s) Addressed:** Supports **RQ1, RQ2, and RQ3** (ensures transparent sample sizes and valid inference).
* **Required Variables or Evidence:** Item-level response completeness logs across the developer survey (`DEV-01`..`DEV-N`) and interview/document completeness records (`MGR-01`..`MGR-0N`).
* **Intended Analytical Procedure:**
  * **Distinguish Structural Skips from Item Non-Response:**
    * Responses skipped due to survey branching (e.g., `B1 = 1 (Never)` skipping `B2–B4`, `C`, `D`; or `B3 = Not applicable`) will be coded as *Not Applicable (Structural Skip)* and excluded from denominators for unapproved-tool items.
    * Items left blank voluntarily by eligible respondents (per informed consent) will be coded as *Missing*.
  * **Pairwise Deletion (Available-Case Analysis):**
    * Given the small target sample (`n` = 25–35), **no statistical imputation** (e.g., mean or regression imputation) will be performed on missing Likert items.
    * Descriptive statistics and Spearman correlations will use available cases per item/pair, reporting the exact valid `n` alongside every statistic.
  * **Screening Exclusions:**
    * Non-consenting (`Q0 = No`) or ineligible (`S1`–`S3`) submissions will be excluded prior to analysis and reported only in a sample-flow summary.
  * **Qualitative & Secondary Data Gaps:**
    * Unasked or non-applicable interview probes (e.g., `Q7b` on NBE Directive No. SBB/83/2022 for non-fintech organizations) will be marked *Not Applicable* rather than missing. Unavailability of non-confidential company IT guidelines will be documented explicitly.
* **Expected Output:**
  * A data-completeness and sample-flow note reporting total responses, screened-out cases, structural skips, and exact valid `n` for each descriptive table and correlation pair.

---

## 7. Limitations and Interpretation Precautions (Planned)

* **Research Question(s) Addressed:** Applies to interpretation across **RQ1, RQ2, and RQ3**.
* **Required Evidence:** Methodological parameters from the approved proposal (`n` = 25–35 survey; `n` = 4–6 interviews; purposive/snowball sampling; cross-sectional self-report design).
* **Intended Analytical Procedure / Interpretation Rules:**
  1. **Small, Non-Probability Sample:** Purposive and snowball sampling across 3–5 accessible organizations limits statistical power and external generalizability; findings will be interpreted as descriptive of participating Addis Ababa teams rather than representative of all Ethiopian software organizations.
  2. **Self-Report & Social Desirability Bias:** Because the study measures self-reported habits rather than technical breach audits, sensitive data-sharing (`D2`–`D5`) may be underreported and informal safety habits (`H3`–`H6`) may be overreported; management accounts (`Q3`–`Q9`) may similarly reflect idealized governance.
  3. **Associational, Non-Causal Inference:** Spearman’s rank correlation ($\rho$) in a cross-sectional survey establishes monotonic association only, not causal direction between workplace factors and sensitive information-sharing.
  4. **Aggregate Cross-Group Comparison (No Matched Dyads):** Strict anonymity prevents linking individual developers (`DEV-XX`) to specific managers (`MGR-XX`) or employers; side-by-side integration reflects aggregate cross-group patterns rather than audited team-by-team matches.
  5. **Adapted Instruments & Pending Operationalization:** Because survey subscales were adapted for the local Addis Ababa context (including FX barriers and Ethiopian regulations), composite reliability (Cronbach's alpha) and the finalized `S3` experience cutoff (6 vs. 12 months) must be verified and documented before interpreting composite correlations.
  6. **Scope Boundary:** No actual source code, logs, or confidential security configurations are collected; conclusions address behavioral and governance patterns rather than forensic security posture.
* **Expected Output:**
  * Explicit methodological caveats and scoped claims in the final research report and presentation, avoiding overgeneralization or causal language.
