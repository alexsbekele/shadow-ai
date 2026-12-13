# Pilot Study Protocol

**Project:** Shadow AI in Software Development: Organizational Governance and Developer Workarounds in Addis Ababa  
**Instruments Covered:**
* Developer Questionnaire ([developer-questionnaire.md](../instruments/questionnaire/developer-questionnaire.md))
* Management Semi-Structured Interview Guide ([management-interview-guide.md](../instruments/interview-guide/management-interview-guide.md))

**Target Pilot Sample:** 3–5 peers (convenience peer sampling)  
**Execution Status (as of December 13, 2026):** Executed for the Management Interview Guide on December 10, 2026 (3 senior software engineering student proxies, 18 minutes; see [pilot-study-summary.md](pilot-study-summary.md) and [revision-log.md](revision-log.md)). The Developer Questionnaire was **not** formally piloted prior to Google Forms deployment, and individual per-session checklists were not archived in `feedback-checklist.md`. *Historical note: Sections 1–5 below preserve the pre-execution protocol drafted against the v0.1 item codes (`Q0`, `S1–S5`, `B–H`, and interview `Q1–Q10`) prior to streamlining to the final `Q1–Q21` and `Q1–Q7` numbering.*

---

## 1. Purpose and Scope

Before launching full-scale data collection (`n` = 25–35 software developers; `n` = 4–6 team leads or IT/security managers), both draft instruments were planned to be pre-tested with **3 to 5 peers** in accordance with the [Research Implementation Plan](../proposal/research-implementation-plan.md).

The pilot study is designed to verify instrument quality, clarity, timing, and ethical comfort—not to generate empirical findings. **Pilot responses will not be merged into the final study dataset.**

---

## 2. Pilot Participants and Ethical Safeguards

* **Participant Profile (3–5 Peers):**
  * Peers with professional or advanced academic software development experience familiar with the Addis Ababa technology ecosystem (e.g., software engineering peers, developers, or senior peers acting as proxies for team leads/IT managers).
  * Where possible, include at least 1–2 peers who can simulate the management/team-lead perspective for the semi-structured interview guide.
* **Informed Consent and Anonymity:**
  * Explain at the start that participation is voluntary and solely for evaluating the research instruments.
  * Reinforce the **data-minimization rule**: pilot participants must **not** share real source code, API keys, passwords, credentials, customer data, or confidential employer information during testing or debriefing.
  * Assign each session a neutral identifier (`PILOT-01` through `PILOT-05`) in [feedback-checklist.md](feedback-checklist.md) without recording personal names or organizations.

---

## 3. Pilot Administration Procedure

Each pilot session follows four steps:

1. **Briefing (2 minutes):**
   * Explain the goal of the pilot (testing wording, timing, flow, and comfort—not evaluating the participant's personal coding habits).
   * Ask the participant to note any confusing words, awkward response options, or uncomfortable items as they go.
2. **Timed Developer Questionnaire Run-Through (Target: 10–15 minutes):**
   * Have the peer complete [developer-questionnaire.md](../instruments/questionnaire/developer-questionnaire.md) independently from `Q0` through `H6` without interruption.
   * Record exact start and end times, and note any points where the peer pauses, re-reads, or asks for clarification.
3. **Mock Management Interview Run-Through (Target: 20–30 minutes):**
   * Conduct a timed mock interview using [management-interview-guide.md](../instruments/interview-guide/management-interview-guide.md) from the Consent Script through `Q10`, including core follow-up probes.
   * Test role-based tailoring (e.g., skipping or adapting `Q7b` on NBE Directive No. SBB/83/2022 for non-fintech roles).
4. **Structured Debriefing & Logging (10–15 minutes):**
   * Walk through the six assessment dimensions using [feedback-checklist.md](feedback-checklist.md).
   * After all 3–5 pilot sessions are complete, consolidate actionable findings and document any instrument edits in [revision-log.md](revision-log.md).

---

## 4. Assessment Framework (Six Core Dimensions)

The 3–5 peer pilot will systematically evaluate the following six areas:

### 4.1 Question Clarity
* **What is assessed:** Whether every instruction, item stem, and routing rule is understood immediately on first reading without verbal explanation from the researcher.
* **How it is assessed:**
  * Track every item where a peer hesitates, asks "what does this mean?", or misinterprets the intent.
  * Specifically test skip logic and routing:
    * `Q0` consent opt-out termination.
    * `S1–S3` screening criteria (including confirming the `S3` 6- vs. 12-month experience cutoff).
    * `B1` skip instruction (*"If Never, skip B2–B4, Section C, and Section D... and continue to Section E"*).
  * Review all items marked `[Validation Flag]` in `developer-questionnaire.md` (`B1–B4`, `C1–C3`, `D2–D5`, `E2–E4`, `F1–F4`, `G1–G6`, `H1–H6`) and `management-interview-guide.md` (`Q2b`, `Q3c`, `Q5a`).

### 4.2 Ambiguous Terminology
* **What is assessed:** Whether technical, regulatory, or Addis Ababa-specific terms are interpreted consistently across peers.
* **How it is assessed:** During debriefing, ask peers to define or paraphrase key terms in their own words, focusing on:
  * **"Unapproved AI coding tools" (Shadow AI):** Check whether the Section B definition clearly distinguishes company-approved enterprise tools from personal/free tools.
  * **Tool-access & agentic terms (`B2`, `C1`, `C3`, `Q6b`):** Verify clarity of *"IDE AI plugins"*, *"agentic plugins"*, *"CLI agents"*, and *"local or self-hosted open-weight models"*.
  * **Local payment & FX terms (`F3`, `F5`, `Q4c`):** Confirm that *"foreign-exchange (FX) shortages"* and *"international payment-card restrictions"* match terminology used by local developers and managers.
  * **Customer PII & test data (`D4`, `G3`, `Q5a`, `Q5b`):** Verify whether *"customer or user details (e.g., names, phone numbers, account details)"* and *"isolated test environments or synthetic (fake) test data"* are concrete and unambiguous.
  * **Informal safety habits (`H3–H5`, `Q9`):** Confirm that *"manually remove or mask"* and *"informal prompt-cleaning"* are understood as intended.
  * **Ethiopian regulatory references (`Q7a–Q7b`):** Check whether interviewees recognize *Personal Data Protection Proclamation No. 1321/2024*, *Critical Infrastructure Cybersecurity Protection Proclamation No. 1426/2026*, and *NBE Directive No. SBB/83/2022*, or need brief plain-language framing.

### 4.3 Questionnaire Completion Time
* **What is assessed:** Whether the full developer questionnaire fits comfortably within the **10–15 minute** target window without causing respondent fatigue or rushing.
* **How it is assessed:**
  * Record start and finish timestamps for each peer's independent completion.
  * Note whether later sections (`Section G` and `Section H`) feel repetitive or rushed.
  * **Decision rule:** If median completion time exceeds **15 minutes**, identify redundant items or overly wordy stems for tightening before deployment.

### 4.4 Response Options
* **What is assessed:** Whether multiple-choice options and Likert scales are exhaustive, mutually exclusive, balanced, and easy to map to real-world experiences.
* **How it is assessed:**
  * Ask peers if any multiple-choice question (`S2`, `S3`, `S4`, `S5`, `B2`, `B3`, `B4`, `C1`, `E1`, `F5`) lacked an option that fit their situation or contained overlapping categories.
  * Verify that *"Not applicable"* / *"None"* / *"I am unsure"* options cleanly handle respondents who do not use AI tools or do not know their organization's policy status.
  * Check 5-point Likert scale alignment:
    * Frequency scales (`1 = Never` to `5 = Always` in `B1`, `C2–C3`, `D1–D5`, `H3–H6`).
    * Agreement scales (`1 = Strongly Disagree` to `5 = Strongly Agree` in `E2–E4`, `F1–F4`, `G1–G6`, `H1–H2`).
  * Confirm whether any statement reads as double-barreled (asking two things at once) on a single 5-point scale.

### 4.5 Sensitive or Uncomfortable Questions
* **What is assessed:** Whether any survey items or interview questions trigger discomfort, defensiveness, fear of workplace repercussions, or social desirability bias.
* **How it is assessed:**
  * Specifically ask peers about their comfort level with:
    * Admitting unapproved AI tool use (`B3–B4`, `C1–C3`).
    * Reporting frequency of sharing private source code, database schemas, production logs with customer PII, or API keys/passwords (`D2–D5`).
    * Endorsing workarounds (`G6`: *"justify using unapproved tools"*).
    * Discussing management monitoring/logs (`Q2b`), procurement/FX bottlenecks (`Q4c`), unapproved data exposure (`Q5a`), or regulatory gaps (`Q7`).
  * Evaluate whether the informed-consent script, anonymity pledge, and neutral wording are sufficient to make respondents feel safe answering honestly.

### 4.6 Interview Question Flow
* **What is assessed:** Whether the [management-interview-guide.md](../instruments/interview-guide/management-interview-guide.md) progresses naturally, maintains engagement, and fits within the **20–30 minute** target duration.
* **How it is assessed:**
  * Evaluate transitions across the 5 sections (Role Context -> Policy Clarity -> Tool Access & FX Barriers -> Security Risks & Compliance -> Formal/Informal Safeguards -> Closing).
  * Check whether any follow-up probe feels repetitive (e.g., overlaps with an earlier answer) or too narrow/broad (such as `Q2b` monitoring methods or `Q3c` policy perception vs. reality).
  * Test selective probing: confirm the interviewer can skip `Q7b` cleanly for non-banking/non-fintech participants and keep the overall conversation within 20–30 minutes.

---

## 5. Planned Readiness Criteria (Pre-Execution Baseline)

In the pre-execution protocol, the instruments were planned to be cleared for full deployment (`n` = 25–35 survey; `n` = 4–6 interviews) once:
1. All 3–5 peer pilot sessions were completed and logged in [feedback-checklist.md](feedback-checklist.md).
2. Median questionnaire completion time fell within **10–15 minutes** and mock interview duration within **20–30 minutes**.
3. Clarity, terminology, response-option, skip-logic, and sensitivity issues were resolved and recorded in [revision-log.md](revision-log.md).
4. The `S3` experience eligibility threshold (6 vs. 12 months) was finalized in [developer-questionnaire.md](../instruments/questionnaire/developer-questionnaire.md).

**Actual Outcome:** Criteria 2 (18-minute interview duration) and 3 (two interview revisions logged as `REV-01` and `REV-02`) were met for the Management Interview Guide. The Developer Questionnaire was deployed directly without formal piloting, individual `feedback-checklist.md` forms were not archived, and the experience eligibility cutoff was not enforced in the deployed form (`analysis/analysis-plan.md` D3).
