# Developer Questionnaire

- **Project:** Shadow AI in Software Development: Organizational Governance and Developer Workarounds in Addis Ababa
- **Target Population:** Professional software developers in local software companies, fintech teams, and organizational IT departments in Addis Ababa, Ethiopia
- **Target Sample Size:** 25–35 developers across 3–5 organizations or technology teams (purposive and snowball sampling)
- **Estimated Completion Time:** 10–15 minutes (21 items)
- **Format:** Anonymous online questionnaire (Google Forms): multiple-choice, checkbox, 5-point Likert-scale, and one optional open-ended item
- **Status:** Final wording taken from the Google Forms version; structure, mapping, and validation notes carried over from the approved draft. 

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

- ( ) Yes → *Continue to Q2*
- ( ) No → *End of survey. Thank the respondent and close the form.*

**Q2.** Which best describes your current role?
*(Mark only one oval.)*

- ( ) Software developer/engineer
- ( ) QA/test engineer
- ( ) DevOps engineer
- ( ) Other technical role

**Q3.** How long have you worked in a software-related role?
*(Mark only one oval.)* **[Validation Flag — eligibility cutoff]**

- ( ) Less than 6 months
- ( ) 6–11 months
- ( ) 12–23 months
- ( ) 2–5 years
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

**Q7.** What do you mainly use AI tools for? *(Select all that apply.)*

- [ ] Writing code
- [ ] Debugging
- [ ] Explaining code
- [ ] Testing
- [ ] Documentation
- [ ] Other

**Q8.** Are the AI tools you use approved by your organization?
*(Mark only one oval.)*

- ( ) All are approved
- ( ) Some are approved
- ( ) None are approved
- ( ) I am not sure

**Q9.** How often do you use an AI tool that has not been officially approved?
*(Mark only one oval.)*

- ( ) Never
- ( ) Rarely
- ( ) Sometimes
- ( ) Often
- ( ) Always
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

| From | Response | Go to |
| :--- | :--- | :--- |
| Q1 | No | End of survey |
| Q1 | Yes | Q2 |
| Q4 | Any | Q5 |
| Q5 | Yes | Q6 |
| Q5 | No | Q14 (skips Sections B–C remainder) |
| Q9 | Any | Q10 |
| Q13 | Any | Q14 |
| Q18 | Any | Q19 |

**Recommended additional logic** (optional, see Revision Notes): Q8 = "All are approved" → Q10; Q10 = "I do not share work information" → Q13.

---

## Coding Guide (for Analysis)

| Item(s) | Coding | Notes |
| :--- | :--- | :--- |
| Q9, Q11, Q12 | Never = 1, Rarely = 2, Sometimes = 3, Often = 4, Always = 5 | "Not sure" = missing |
| Q14–Q18 | Strongly disagree = 1 … Strongly agree = 5 | **Q17 is negatively worded**: reverse-code (6 − x) before combining with Q16 |
| Q19 | Not concerned = 1 … Extremely concerned = 5 | |
| Q8 | All approved = 1, Some = 2, None = 3 | "Not sure" = missing; treat as ordinal |
| Q10 | One 0/1 indicator per option | Risk-exposure count: Work-related source code, Database structures, Error messages or logs, Customer-related information (range 0–4) |
| Q13 | Website/browser = 1, Code-editor assistant = 2, Plugin with project-file access = 3, Tool that runs commands = 4 | Ordinal access level; "Not sure" = missing |
| Q20 | Use without checking = 1, Review it or Test it = 2, Review and test = 3 | "I do not use AI-generated code" = not applicable |
| Q6, Q7 | One 0/1 indicator per option | Descriptive only |
| Q21 | Thematic coding | Qualitative; compare against interview themes |

With n = 25–35, report medians and IQRs, and use Spearman's rank correlation for ordinal associations. Treat results as exploratory.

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

## Revision Notes (Changes from the Google Form PDF)

The wording of all 21 items follows the PDF. These structural and typographical corrections should be applied to the live form before piloting:

1. **Q1 skip logic:** the PDF shows both "Yes" and "No" routing to Q2. "No" should end the survey (submit-and-close section).
2. **Q3 answer options:** the PDF options ("6 months–1 year", "1–2 years", "3–5 years") overlap at 1 and 2 years and leave a gap between 2 and 3 years. Replaced with non-overlapping bands. Decide whether "Less than 6 months" (and possibly "6–11 months") screens respondents out.
3. **Q6 and Q8:** removed the option "I do not use AI tools". Only respondents who answered "Yes" to Q5 reach these items, so the option is contradictory. Q13 likewise.
4. **Q9 scale:** replaced "Occasionally / Sometimes" (near-synonyms) with "Rarely / Sometimes" and added "Always", matching the Q11–Q12 frequency scale.
5. **Q7 typo:** "Explaning code" → "Explaining code".
6. **Q17, Q18 formatting:** inconsistent capitalization of scale labels ("Strongly Agree" vs. "Strongly agree") standardized.
7. **Q20–Q21:** the PDF export prints the number twice ("20. 20."). Delete the number from the question text in Google Forms.
8. **Q13 skip:** the "Skip to question 14" on the PDF is section navigation only; no change needed.
9. **Optional skip logic:** Q8 = "All are approved" → skip Q9; Q10 = "I do not share work information" → skip Q11–Q12.
10. **Q18 wording:** "encourage developers" is third-person while the rest of the scale is personal. Consider "Workload or deadlines encourage me to use AI tools."
11. **Q4 eligibility:** the form does not ask whether the respondent works in Addis Ababa; see Appendix item X1.

---

## Appendix: Optional Items from the Draft Not Covered by the Google Form

The approved draft measured several constructs that the shorter Google Form does not capture. If the research questions require them, add the items below (all use the 5-point agreement scale unless noted). Each adds roughly 30 seconds.

| ID | Item | Draft source | Why add it |
| :--- | :--- | :--- | :--- |
| **X1** | Are you currently working in Addis Ababa, Ethiopia? (Yes / No → end survey) | S1 | Enforces the geographic eligibility criterion |
| **X2** | Foreign-exchange (FX) shortages or international payment-card restrictions make it difficult to pay for approved or enterprise AI tools. | F3 | Local barrier central to RQ2; not covered by `Q16–Q17` |
| **X3** | The lack of isolated test environments or synthetic (fake) test data increases pressure to debug directly with real data or logs. | G3 | Links workload to outgoing data-exposure risk |
| **X4** | Using AI coding tools significantly increases my coding speed and task completion. | G4 | Perceived productivity benefit (RQ2 predictor) |
| **X5** | Sharing private source code or customer data with free external AI tools creates serious security or legal risks for my organization. | H1 | Clearer risk-perception measure than `Q19` alone |
| **X6** | Does your organization have a formal written AI policy? (Yes, clearly communicated / Yes, but vague / No / Do not know) | E1 | Distinguishes policy existence from policy clarity (`Q14–Q15`) |

---

## Validation and Deployment Notes

This questionnaire was administered via Google Forms (`n = 16` submissions, `n = 14` consenting respondents analyzed). It was **not** formally pre-tested in the pilot study, and the pre-deployment `Revision Notes` and optional `Appendix` items (`X1`–`X6`) above were not incorporated into the deployed form (see `analysis/analysis-plan.md` Declarations D2–D6 and D11 for resulting analytical adjustments):

1. **Peer pilot (3–5 peers):** check wording, skip logic (`Q1`, `Q5`), local terminology (e.g., "plugin", "logs", "customer-related information"), and completion time (target 10–15 minutes).
2. **Experience cutoff:** finalize whether `Q3` "6–11 months" is included (6- vs. 12-month threshold) and configure screen-out accordingly.
3. **Reliability limits:** most constructs are single items, so Cronbach's alpha is not available for them. For two-item pairs (`Q14–Q15`; `Q16`/reverse-coded `Q17`) report the Spearman–Brown coefficient or inter-item correlation. If composite scores are needed, add items from the Appendix.
4. **Handling "Not sure" and "Prefer not to say":** code as missing and report counts, because they are substantively informative about policy awareness.
5. **Ethics check:** confirm that the form collects no email, name, or IP-linked identifiers (turn off "Collect email addresses" and "Limit to 1 response" if it forces sign-in).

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
