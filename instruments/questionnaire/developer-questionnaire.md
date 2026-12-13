# Developer Questionnaire

- **Project:** Shadow AI in Software Development: Organizational Governance and Developer Workarounds in Addis Ababa
- **Target Population:** Professional software developers in local software companies, fintech teams, and organizational IT departments in Addis Ababa, Ethiopia
- **Target Sample Size:** 25–35 developers across 3–5 organizations or technology teams (purposive and snowball sampling) · **Achieved:** `n = 14` consenting respondents (16 submissions)
- **Estimated Completion Time:** 10–15 minutes (21 items)
- **Format:** Anonymous online questionnaire (Google Forms): multiple-choice, checkbox, 5-point Likert-scale, and one optional open-ended item
- **Status:** Deployed instrument record aligned with the live Google Form export ([developer-questionnaire2.pdf](developer-questionnaire2.pdf)) and cleaned dataset (`data/processed/survey/survey_clean.csv`). Post-hoc notes below document proposed pre-deployment revisions that were not applied to the live form.

## Participant Information and Informed Consent

*(Displayed on the first page of the form.)*

**Hello,**

We are conducting a student research study about how software developers in Addis Ababa use AI tools in their work and how organizations guide their use.

- **Voluntary participation:** Taking part is voluntary. You may skip any question you prefer not to answer, or stop at any time before submitting, without any consequence.
- **Anonymity:** You do not need to provide your name or the name of your organization. We do not collect your name, email address, phone number, employer name, or project names. Your answers will be analyzed in aggregate and used for academic purposes only.
- **Data-minimization reminder:** Please do **not** enter any names, passwords, API keys, source code, customer data, or other confidential workplace information in your answers.

Thank you for your time and participation.

\* Indicates required question

---

## Section A. About Your Work

**Q1.** Do you agree to take part in this study? \*
*(Mark only one oval.)*

- ( ) Yes → *Skip to question 2*
- ( ) No *(no explicit form termination branch in the deployed PDF; the 2 non-consenting respondents submitted blank forms and were excluded prior to analysis)*

**Q2.** Which best describes your current role?
*(Mark only one oval.)*

- ( ) Software developer/engineer
- ( ) QA/test engineer
- ( ) DevOps engineer
- ( ) Other technical role

**Q3.** How long have you worked in a software-related role?
*(Mark only one oval.)* *(Note: the 6- vs. 12-month eligibility cutoff was not enforced in the deployed form; all 14 consenting respondents were retained.)*

- ( ) Less than 6 months
- ( ) 6 months–1 year
- ( ) 1–2 years
- ( ) 3–5 years
- ( ) More than 5 years

**Q4.** What type of organization do you work in?
*(Mark only one oval.)*

- ( ) Software company
- ( ) Fintech
- ( ) IT department
- ( ) Other
- ( ) Prefer not to say

→ *Continue to Section B (Q5).*

---

## Section B. AI Use at Work

> **Working definition for this study:** *Unapproved AI tools* (Shadow AI) are AI chatbots, IDE plugins, or coding assistants used for work tasks without explicit organizational approval or outside official IT guidelines.

**Q5.** Do you use AI tools for your software development work?
*(Mark only one oval.)*

- ( ) Yes → *Continue to Q6*
- ( ) No → *Skip to Q14*

**Q6.** Which AI tools do you use? *(Select all that apply.)*

- [ ] AI chat tools
- [ ] AI coding assistants
- [ ] IDE/editor plugins
- [ ] Other
- [ ] I do not use AI tools *(included in deployed form; unselected)*

**Q7.** What do you mainly use AI tools for? *(Select all that apply.)*

- [ ] Writing code
- [ ] Debugging
- [ ] Explaining code *(spelled "Explaning code" in the deployed Google Form)*
- [ ] Testing
- [ ] Documentation
- [ ] Other

**Q8.** Are the AI tools you use approved by your organization?
*(Mark only one oval.)*

- ( ) All are approved
- ( ) Some are approved
- ( ) None are approved
- ( ) I am not sure
- ( ) I do not use AI tools *(included in deployed form; unselected)*

**Q9.** How often do you use an AI tool that has not been officially approved?
*(Mark only one oval.)*

- ( ) Never
- ( ) Occasionally
- ( ) Sometimes
- ( ) Often
- ( ) Not sure

→ *Continue to Section C (Q10).*

---

## Section C. Information and Tool Access

*Reminder: do not provide any actual code, credentials, or company details. Answer based on your usual habits.*

**Q10.** What kind of information do you usually share with AI tools? *(Select all that apply.)*

- [ ] General coding questions
- [ ] Sample code
- [ ] Work-related source code
- [ ] Database structures
- [ ] Error messages or logs
- [ ] Customer-related information
- [ ] I do not share work information *(exclusive option)*

**Q11.** How often do you share company-specific or confidential work information with an AI tool?
*(Mark only one oval.)*

- ( ) Never
- ( ) Rarely
- ( ) Sometimes
- ( ) Often
- ( ) Always
- ( ) Not sure

**Q12.** Before sharing work information, how often do you remove details such as names or other identifying information?
*(Mark only one oval.)*

- ( ) Never
- ( ) Rarely
- ( ) Sometimes
- ( ) Often
- ( ) Always
- ( ) Not sure

**Q13.** How do you mainly access AI tools for development work?
*(Mark only one oval.)*

- ( ) Website or browser
- ( ) AI assistant in a code editor
- ( ) Plugin with access to project files
- ( ) Tool that can run commands or perform actions
- ( ) Not sure
- ( ) I do not use AI tools *(included in deployed form; unselected)*

→ *Continue to Section D (Q14).*

---

## Section D. Workplace Policies and Conditions

*For Q14–Q18, mark one oval per statement.*
*(Scale: 1 = Strongly disagree, 2 = Disagree, 3 = Neutral, 4 = Agree, 5 = Strongly agree)*

| Item | Statement | 1 | 2 | 3 | 4 | 5 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Q14** | My organization has clear rules about using AI tools at work. | ( ) | ( ) | ( ) | ( ) | ( ) |
| **Q15** | I know which AI tools are allowed in my workplace. | ( ) | ( ) | ( ) | ( ) | ( ) |
| **Q16** | My organization provides suitable AI tools for my work. | ( ) | ( ) | ( ) | ( ) | ( ) |
| **Q17** | Getting access to approved AI tools is difficult in my workplace. | ( ) | ( ) | ( ) | ( ) | ( ) |
| **Q18** | Workload or deadlines encourage developers to use AI tools. | ( ) | ( ) | ( ) | ( ) | ( ) |

→ *Continue to Section E (Q19).*

---

## Section E. Risks and Safeguards

**Q19.** How concerned are you about sharing work information with external AI tools?
*(Mark only one oval.)*

- ( ) Not concerned
- ( ) Slightly concerned
- ( ) Moderately concerned
- ( ) Very concerned
- ( ) Extremely concerned

**Q20.** What do you usually do before using AI-generated code in a project?
*(Mark only one oval.)*

- ( ) Review it
- ( ) Test it
- ( ) Review it and test it
- ( ) Use it without checking
- ( ) I do not use AI-generated code

**Q21.** What would help your team use AI tools safely and effectively? *(Optional, open-ended)*

`______________________________________________________________`

**End of questionnaire. Thank you for your participation.**

---

## Skip Logic Summary

| From | Response | Deployed Form Behavior |
| :--- | :--- | :--- |
| Q1 | No | No explicit branch configured in the deployed PDF; the 2 "No" respondents left Q2–Q21 blank and were excluded before analysis |
| Q1 | Yes | Q2 |
| Q4 | Any | Q5 |
| Q5 | Yes | Q6 |
| Q5 | No | Configured to skip to Q14 (not triggered because all 14 consenting respondents answered "Yes") |
| Q13 | Any | Continues to Section D (Q14) |
| Q18 | Any | Continues to Section E (Q19) |

*Note: Optional skip logic for `Q8 = "All are approved"` and `Q10 = "I do not share work information"` was not implemented in the deployed form; consequently, there were no structural skips among the `n = 14` consenting respondents (see `analysis/analysis-plan.md` D11).*

---

## Coding Guide (for Analysis)

This coding matches `analysis/survey_analysis.py` as executed on `n = 14`:

| Item(s) | Coding | Notes |
| :--- | :--- | :--- |
| Q9 | Never = 1, Occasionally = 2, Sometimes = 3, Often = 4 | "Not sure" = missing (`Always` was not an option in the deployed form) |
| Q11, Q12 | Never = 1, Rarely = 2, Sometimes = 3, Often = 4, Always = 5 | "Not sure" = missing (no "Often" or "Always" occurred on Q11) |
| Q14–Q18 | Strongly disagree = 1 … Strongly agree = 5 | Single items analyzed directly (no composite scores computed; Q17 reflects difficulty accessing approved tools) |
| Q19 | Not concerned = 1 … Extremely concerned = 5 | Descriptive frequencies |
| Q8 | Categorical / approval status | Descriptive frequencies (`All`, `Some`, `None`, `I am not sure`) |
| Q10 | One 0/1 indicator per option | Sensitive-types count (`0–4`): Work-related source code, Database structures, Error messages or logs, Customer-related information |
| Q13 | Categorical access mode | Descriptive frequencies (Website/browser, Editor assistant, Project-file plugin, Command-running tool, Not sure) |
| Q20 | Categorical verification habit | Descriptive frequencies (Review and test, Test only, Use without checking) |
| Q6, Q7 | One 0/1 indicator per option (semicolon-split in CSV) | Descriptive only |
| Q21 | Open-ended text | Received 0 responses |

With `n = 14`, analysis reported counts, percentages, `M (SD)` for Likert items (`Q14–Q18`) and the sensitive-types count (`Q10`), and exploratory two-tailed Spearman's rank correlations (`survey_analysis.py`).

---

## Question-to-Research-Objective and RQ Mapping

| Item(s) | Measurement Area | Research Question(s) | Specific Objective(s) | Source / Adaptation Status | Validation Flag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Q1–Q4** | Consent, screening, and anonymous background | Eligibility and sample description | Supports Objectives 1–3 | Newly developed per proposal inclusion criteria and ethics plan | **Yes**: confirm 6- vs. 12-month cutoff (`Q3`) before deployment |
| **Q5–Q9** | 1. AI tool usage and approval status | **RQ1**, **RQ3** | **Objective 1**, **Objective 3** | Adapted from Shadow IT usage and approval concepts (Haag & Eckhardt, 2017; Shunmugasundaram et al., 2026) | Pilot clarity check |
| **Q10–Q11** | 2. Information-sharing sensitivity | **RQ1** (descriptive), **RQ2** (outcome variable) | **Objective 1**, **Objective 2** | Contextualized from Shadow IT data-exposure and AI prompt-leakage literature (Shunmugasundaram et al., 2026; Haag et al., 2019) | **Yes**: `Q10` replaces the draft's five-item D1–D5 matrix, so use the Q10 sensitive-item count and `Q11` as outcome variables |
| **Q13** | 3. Level of tool access | **RQ1**, **RQ3** | **Objective 1**, **Objective 3** | Adapted from AI autonomy and tool-access framing (Berente et al., 2021; Shunmugasundaram et al., 2026) | Pilot clarity check |
| **Q14–Q15** | 4. AI policy clarity | **RQ2** (predictor), **RQ3** (comparison) | **Objective 2**, **Objective 3** | Adapted from Shadow IT policy/governance clarity constructs (Haag et al., 2019; Ferede et al., 2026) | **Yes**: two-item scale; report inter-item correlation |
| **Q16–Q17** | 5. Access to approved AI tools | **RQ2** (predictor), **RQ3** (comparison) | **Objective 2**, **Objective 3** | Adapted from Theory of Workarounds / tool obstruction (Alter, 2014; Ferneley & Sobreperez, 2006) | **Yes**: reverse-code `Q17`; FX/payment wording not covered (see Appendix) |
| **Q18** | 6. Workload pressure | **RQ2** (predictor) | **Objective 2** | Adapted from Shadow IT deadline-pressure drivers (Haag et al., 2019; Alter, 2014) | **Yes**: single item; consider first-person wording |
| **Q12** | 7. Informal safety habits (identifier removal) | **RQ3** (developer perspective) | **Objective 3** | Newly developed for informal prompt-cleaning habits | **Yes**: align with interview guide Q4 probe on informal habits |
| **Q19** | 7. Risk perception | **RQ3** | **Objective 3** | Adapted from outgoing-leak risk studies (Shunmugasundaram et al., 2026) | Pilot clarity check |
| **Q20** | 7. Verification of AI-generated code | **RQ3** | **Objective 3** | Adapted from insecure AI code studies (Pearce et al., 2022; Perry et al., 2023) | Pilot clarity check |
| **Q21** | Open-ended recommendations | **RQ3** | **Objective 3** | Newly developed | No |

---

## Pre-Deployment Revisions Proposed in Draft (Not Applied to Live Form)

During instrument review, the following edits were proposed against [developer-questionnaire2.pdf](developer-questionnaire2.pdf), but the live Google Form was deployed without applying them. They are preserved here for methodological transparency:

1. **Q1 skip logic:** The PDF did not specify an explicit termination branch for "No" (though the 2 non-consenting respondents left Q2–Q21 blank and were excluded).
2. **Q3 answer options:** The deployed options ("6 months–1 year", "1–2 years", "3–5 years") have boundary overlap at 1 and 2 years and a gap between 2 and 3 years, and no automated minimum-experience screen-out was configured.
3. **Q6, Q8, and Q13:** Retained the option "I do not use AI tools" in the deployed form (0 selections among the 14 consenting AI users).
4. **Q9 scale:** Deployed with "Occasionally" instead of "Rarely" and without an "Always" option; `survey_analysis.py` maps `"occasionally"` to 2.
5. **Q7 typo:** Deployed form spelled "Explaning code".
6. **Q16, Q18 capitalization:** Deployed form used `"Strongly Agree"` on Q16 and Q18 vs. `"Strongly agree"` on Q17 (handled via case-insensitive normalization in `survey_analysis.py`).
7. **Q20–Q21 numbering:** Deployed PDF printed duplicated question numbers (`20. 20.`).
8. **Optional skip logic:** Q8 = "All are approved" and Q10 = "I do not share work information" skip rules were not implemented.
9. **Q18 wording:** Deployed with third-person phrasing ("encourage developers") rather than first-person ("encourage me").
10. **Geographic eligibility:** No explicit "working in Addis Ababa" screening item was added (see Appendix item X1); recruitment targeted Addis Ababa software practitioners directly.

---

## Appendix: Optional Items from the Draft Not Covered by the Google Form

The approved proposal and early v0.1 draft included constructs that the deployed 21-item Google Form did not capture. None of `X1`–`X6` were added to the deployed form; their omission is documented in `analysis/analysis-plan.md` (D3–D4):

| ID | Item | Draft source | Impact of Omission |
| :--- | :--- | :--- | :--- |
| **X1** | Are you currently working in Addis Ababa, Ethiopia? (Yes / No → end survey) | S1 | Geographic eligibility relied on purposive/snowball recruitment rather than a form gate |
| **X2** | Foreign-exchange (FX) shortages or international payment-card restrictions make it difficult to pay for approved or enterprise AI tools. | F3 | FX/payment barriers were captured qualitatively in interviews (`P01`–`P03`) rather than in the survey |
| **X3** | The lack of isolated test environments or synthetic (fake) test data increases pressure to debug directly with real data or logs. | G3 | Lack of synthetic test data emerged in interviews (`P01`) rather than survey items |
| **X4** | Using AI coding tools significantly increases my coding speed and task completion. | G4 | Perceived productivity benefits (RQ2 IV4) were not measured in the survey |
| **X5** | Sharing private source code or customer data with free external AI tools creates serious security or legal risks for my organization. | H1 | Risk concern was measured via `Q19` rather than a dedicated legal/security agreement item |
| **X6** | Does your organization have a formal written AI policy? (Yes, clearly communicated / Yes, but vague / No / Do not know) | E1 | Policy clarity and awareness were measured via `Q14–Q15` only |

---

## Validation and Deployment Summary

This questionnaire was administered via Google Forms (`n = 16` submissions, `n = 14` consenting respondents analyzed; `data/raw/survey/google-forms-export.xlsx` and `data/processed/survey/survey_clean.csv`). Key execution facts (see `analysis/analysis-plan.md` Declarations D2–D6 and D11):

1. **Pilot status:** The Developer Questionnaire was **not** formally pre-tested in the pilot study (only the Management Interview Guide was piloted on December 10, 2026).
2. **Experience cutoff:** No minimum-experience screen was applied; 4 of 14 respondents (`28.6%`) reported `< 6 months` experience and 8 of 14 (`57.1%`) reported `< 1 year`.
3. **Single-item measures:** Most constructs used single items, so Cronbach's alpha was not computed.
4. **"Not sure" and blank handling:** In `Q4`, 1 respondent (`R03`) left organization type blank (`n = 13` valid). In `Q11`, 1 `"Not sure"` response (`R02`) was excluded from Spearman correlations (`n = 13` valid). `Q21` received 0 responses.
5. **Anonymity check:** The deployed form did not collect names, email addresses, IP addresses, or employer identifiers; timestamps and consent columns were stripped during anonymization (`R01`–`R14`).

---

## References (APA 7th Edition)

* Alter, S. (2014). Theory of workarounds. *Communications of the Association for Information Systems*, *34*, Article 55, 1041–1066. https://doi.org/10.17705/1CAIS.03455
* Berente, N., Gu, B., Recker, J., & Santhanam, R. (2021). Managing artificial intelligence. *MIS Quarterly*, *45*(3), 1433–1450. https://doi.org/10.25300/MISQ/2021/16274
* Ferede, D. M., Shin, S. I., Thomas, D., Hailemariam, G., & Negash, S. (2026). AI in Ethiopia: Progress analysis technique and recommendations for implementing sustainable development. *Communications of the Association for Information Systems*, *58*, 1289–1319. https://doi.org/10.17705/1CAIS.05857
* Ferneley, E. H., & Sobreperez, P. (2006). Resist, comply or workaround? An examination of different facets of user engagement with information systems. *European Journal of Information Systems*, *15*(4), 345–356. https://doi.org/10.1057/palgrave.ejis.3000629
* Haag, S., & Eckhardt, A. (2017). Shadow IT. *Business & Information Systems Engineering*, *59*(6), 469–473. https://doi.org/10.1007/s12599-017-0497-x
* Haag, S., Eckhardt, A., & Schwarz, A. (2019). The acceptance of justifications among shadow IT users and nonusers—An empirical analysis. *Information & Management*, *56*(5), 731–741. https://doi.org/10.1016/j.im.2018.11.006
* Pearce, H., Ahmad, B., Tan, B., Dolan-Gavitt, B., & Karri, R. (2022). Asleep at the keyboard? Assessing the security of GitHub Copilot's code contributions. In *2022 IEEE Symposium on Security and Privacy (SP)* (pp. 754–768). IEEE. https://doi.org/10.1109/SP46214.2022.9833571
* Perry, N., Srivastava, M., Kumar, D., & Boneh, D. (2023). Do users write more insecure code with AI assistants? In *Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security* (pp. 2785–2799). ACM. https://doi.org/10.1145/3576915.3623157
* Shunmugasundaram, M., Gangadharan, S., Dave, R., Kala, S., & Michael, O. P. (2026). Shadow AI as the new Shadow IT: Governance blind spots in autonomous enterprise systems. *EDPACS*. Advance online publication. https://doi.org/10.1080/07366981.2026.2679653
