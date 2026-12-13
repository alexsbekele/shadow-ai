# Research Implementation Plan

**Project Title:** Shadow AI in Software Development: Organizational Governance and Developer Workarounds in Addis Ababa  
**Basis:** Instructor-approved research proposal ([Shadow_AI_Approved_Proposal.pdf](Shadow_AI_Approved_Proposal.pdf)). *(Note: [Shadow_AI_Research_Implementation_Plan.pdf](Shadow_AI_Research_Implementation_Plan.pdf) archives Sections 1–9 of this plan in PDF format; this Markdown file adds the final implementation status table below.)*

---

## Implementation Status: Approved Plan vs. Executed Work

This document records the research design from the approved proposal alongside its final implementation status as of **December 13, 2026**. Deviations between the planned design and the executed study are documented transparently in [analysis/analysis-plan.md](../analysis/analysis-plan.md).

| Status | Activity | Actual Implementation Notes |
| :--- | :--- | :--- |
| **Completed** | Research proposal approval | `Shadow_AI_Approved_Proposal.pdf` approved as the authoritative methodology baseline. |
| **Completed** | Project context and repository setup | Scope, research questions, and repository folder structure initialized. |
| **Completed** | Finalize instruments | Developed the 21-item Developer Questionnaire (`instruments/questionnaire/`) and 7-question Management Interview Guide (`instruments/interview-guide/`). *(Note: the deployed Google Form omitted the automated 6/12-month experience cutoff and the perceived-productivity-benefits items; see `analysis/analysis-plan.md` D3–D4.)* |
| **Partially Completed** | Pilot testing | The **Management Interview Guide** was pilot-tested on December 10, 2026 with 3 senior software engineering students (18 minutes; revisions to Q3 and Q4 documented in `pilot-study/pilot-study-summary.md`). The **Developer Questionnaire** was not formally piloted prior to deployment. |
| **Completed** | Participant recruitment & data collection | Collected `n = 16` survey submissions (`n = 14` consenting, vs. target 25–35) and `n = 3` management interviews (`P01`–`P03` on Dec 8, 10, 11, 2026, vs. target 4–6). No secondary company IT/security guidelines were obtained. |
| **Completed** | Data cleaning, analysis, & integration | Executed Python quantitative analysis (`analysis/survey_analysis.py`), 6-phase thematic analysis (`analysis/interview_codebook.md`), and RQ1–RQ3 joint display (`analysis/joint_display.md`). |
| **Completed** | Final reporting & deliverables | Produced the final report (`report/Shadow_AI_Final_Report_Revised.pdf`), presentation slides (`presentation/Shadow-AI-in-Software-Development.pptx`), anonymized dataset, analysis files, contribution statement, and AI usage declaration. |

---

## 1. Research Approach and Design

This study employs a **descriptive mixed-methods design** in which quantitative survey data from software developers and qualitative interview data from team leads or IT managers are collected concurrently during the same period, analyzed separately, and integrated through a side-by-side comparison table organized around Research Questions 1–3 (RQ1–RQ3).

In keeping with an Information Systems (IS) governance and behavioral study grounded in Shadow IT (Haag & Eckhardt, 2017; Ferneley & Sobreperez, 2006; Haag et al., 2019), Alter’s (2014) Theory of Workarounds, and AI management literature (Berente et al., 2021; Shunmugasundaram et al., 2026), the design measures **self-reported** information-sharing habits, workaround drivers, and risk perceptions rather than conducting technical breach audits.

---

## 2. Target Population and Inclusion Criteria

The study is situated within local software companies, fintech teams, and organizational IT departments in **Addis Ababa, Ethiopia**.

* **Primary Population 1 — Software Developers:** Professional software developers currently working in local software companies, fintech teams, or organizational IT departments in Addis Ababa, with **at least 6 to 12 months of work experience** *(baseline proposal criterion; in execution, the deployed Google Form did not apply an automated minimum-experience filter, so all 14 consenting respondents were analyzed—see [analysis-plan.md](../analysis/analysis-plan.md) D3)*.
* **Primary Population 2 — Management and Technical Leads:** Team leads, senior engineers, or IT/security managers within participating or comparable local technology organizations in Addis Ababa who oversee software development workflows or IT policies.
* **Secondary Sources:** Peer-reviewed IS and cybersecurity literature; Ethiopian technology regulations—specifically the *Personal Data Protection Proclamation No. 1321/2024* (FDRE, 2024), the *Critical Infrastructure Cybersecurity Protection Proclamation No. 1426/2026* (FDRE, 2026), and the National Bank of Ethiopia’s *Directive No. SBB/83/2022* (NBE, 2022); and non-confidential company IT or security guidelines where available.

---

## 3. Sampling Strategy

* **Developer Survey:** **Purposive and snowball sampling** will be used to recruit eligible software developers across accessible software organizations and technology teams in Addis Ababa.
* **Management Interviews:** **Purposive sampling** will be used to select team leads or IT managers from participating or comparable local technology organizations who have direct oversight of development workflows or IT governance.
* **Questionnaire Pilot:** Convenience peer sampling will be used to pre-test the survey instrument for clarity before full distribution.

---

## 4. Target Sample Sizes

| Component | Target Sample Size / Scope | Purpose |
| :--- | :--- | :--- |
| **Questionnaire Pilot** | **3 to 5** peers | Verify question clarity and wording prior to distribution *(planned in proposal; in practice, the Management Interview Guide was piloted with 3 peers while the questionnaire was not formally piloted)*. |
| **Developer Survey** | **25 to 35** software developers across **3 to 5** accessible organizations or tech teams | Quantify tool-use patterns, data sensitivity, tool access, workplace drivers, and safety habits (RQ1–RQ3). |
| **Management Interviews** | **4 to 6** team leads or IT managers | Capture organizational governance, purchasing/FX barriers, regulatory compliance views, risks, and safeguards (RQ3). |

---

## 5. Data Collection Procedures (Approved Plan)

The approved proposal specified the following sequence of instrument development, piloting, and data collection (see the status table above and `analysis/analysis-plan.md` for actual execution details):

1. **Instrument Development and Adaptation:**
   * *Anonymous Structured Questionnaire (Developers):* Using simple multiple-choice and 5-point Likert-scale items adapted from prior Shadow IT and workaround research (Alter, 2014; Haag et al., 2019), the survey will measure seven constructs: (1) AI tool usage and approval status, (2) information-sharing sensitivity (general coding syntax vs. private source code, database schemas, logs containing customer data, and API credentials), (3) level of tool access (web-based chat vs. IDE plugins with file access), (4) AI policy clarity, (5) access to approved AI tools (including purchasing and foreign-exchange/payment barriers), (6) workload pressure and perceived productivity benefits, and (7) risk perceptions and informal safety habits (e.g., removing company names, customer data, or keys before prompting).
   * *Semi-Structured Interview Guide (Management):* Designed for short, **20-to-30-minute** interviews mirroring the survey topics to explore existing AI guidelines, purchasing and FX licensing barriers, data confidentiality and regulatory compliance views (Proclamations No. 1321/2024 and No. 1426/2026; NBE Directive No. SBB/83/2022), perceived outgoing and incoming security risks, and formal or informal safeguards.
2. **Planned Pilot Testing:** Prior to distribution, the questionnaire will be pilot-tested with **3 to 5 peers** to verify clarity; any resulting revisions will be documented in `pilot-study/`.
3. **Concurrent Data Collection:** The finalized anonymous questionnaire and semi-structured interviews will be administered during the same collection window. Non-confidential company IT or security guidelines will be collected where available to provide organizational context.

---

## 6. Ethical Considerations

* **Survey Anonymity and Data Minimization:** The developer questionnaire will be strictly anonymous. **No** personal names, employer names, credentials, or actual source code will be collected.
* **Interview Confidentiality:** All interview notes and transcripts will be anonymized prior to analysis and storage.
* **Consent, Data Governance, and Reporting:** Informed-consent wording, voluntary participation, and data-minimization procedures were finalized prior to recruitment, submitted datasets were cleaned and anonymized (`data/processed/survey/survey_clean.csv`; `data/raw/interviews/PO1.pdf`–`PO3.pdf`), and an Ethics Statement is included as Appendix B in the final report (`report/Shadow_AI_Final_Report_Revised.pdf`).

---

## 7. Quantitative Analysis Plan

Quantitative survey data were analyzed using **Python** (`pandas`, `scipy`) via [`analysis/survey_analysis.py`](../analysis/survey_analysis.py) *(chosen from the approved Excel/SPSS/Python options)*:

* **Descriptive Statistics (RQ1 & RQ3):** Frequencies, percentages, means, and standard deviations summarize AI tool-use patterns, approval status, policy awareness, tool access levels, and informal prompt-cleaning habits.
* **Inferential Analysis (RQ2):** **Spearman’s rank correlation** tests the relationships between the measured workplace factors (*AI Policy Clarity*, *Access to Approved AI Tools*, and *Workload Pressure*) and developers’ *Sensitive Information-Sharing* habits *(note: Perceived Productivity Benefits was omitted from the deployed form, and subgroup tests were not run due to `n = 14`; see `analysis/analysis-plan.md` D4–D7)*.

---

## 8. Qualitative Analysis Plan

Qualitative data from anonymized management interview transcripts will be analyzed using **basic thematic analysis** (addressing RQ3 and contextualizing RQ1–RQ2). Responses will be grouped into four primary themes:

1. **Policy clarity** (existence, communication, and specificity of AI rules)
2. **Tool access and payment barriers** (procurement procedures, FX constraints, and licensing)
3. **Perceived risks** (outgoing data exposure and incoming code vulnerabilities, alongside regulatory compliance)
4. **Current safeguards** (formal controls and informal practices)

Where non-confidential company IT or security guidelines were available, the plan was to review them as secondary context alongside the interview themes *(none were obtained during data collection)*.

---

## 9. Mixed-Methods Integration

Following separate quantitative and qualitative analyses, findings will be integrated in a **side-by-side summary table organized around RQ1–RQ3**. This joint display will juxtapose descriptive and inferential developer survey results against management interview themes to identify areas of **agreement**, **divergence**, and **visibility gaps** between day-to-day developer Shadow AI practices (including informal prompt-cleaning habits) and management accounts of AI governance, security risks, and safeguards.
