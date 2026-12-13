# Management Interview Guide

- **Project:** Shadow AI in Software Development: Organizational Governance and Developer Workarounds in Addis Ababa
- **Target Population:** Team leads, senior engineers, and IT/security managers involved in software development workflows or organizational IT policies in Addis Ababa, Ethiopia
- **Target Sample Size:** 4–6 participants (purposive sampling) · **Achieved:** `n = 3` (`P01`–`P03`)
- **Target Duration:** 20–30 minutes *(pilot completed in 18 minutes)*
- **Format:** Semi-structured interview (7 core open-ended questions, optional follow-up questions, closing question)
- **Status:** Core wording aligned with [management-interview-guide.pdf](management-interview-guide.pdf), incorporating the December 10, 2026 pilot revisions to Q3 and Q4; optional `[Local probe]` items from the earlier draft and the RQ/objective mapping are preserved for documentation.

## Purpose of the Interview

This interview explores how organizations guide the use of AI tools in software development, the challenges developers may face, and the safeguards used to protect information and code.

---

## Interviewer Preparation and Ethical Protocol

1. **Anonymization:** Assign each participant a code (e.g., `P01`–`P03`, matching `management-interview-guide.pdf`; earlier drafts used `MGR-01`). Do **not** record personal names, employer names, actual source code, credentials, or confidential system configurations in notes, transcripts, or the final dataset.
2. **Pacing:** Use the optional follow-up probes selectively based on the participant's role (e.g., team lead vs. IT/security manager). Probes marked **[Local probe]** come from the approved draft and are lower priority if time is short.
3. **Recording:** Audio recording is optional. Start recording only if the participant gives permission. If permission is not given, do not record, and take notes only if the participant agrees. Delete audio after anonymized transcription.
4. **Secondary documents (optional):** At the end, ask whether the organization has a shareable, non-confidential IT or AI usage guideline for background context.

---

## Interview Information

| Field | Entry |
| :--- | :--- |
| Date | |
| Interview ID (e.g., `P01`) | |
| Participant role | |
| Interview mode (in person / online) | |
| Interviewer | |
| Start / end time (optional) | |

---

## Opening Statement and Consent

*(Read aloud, or provide in writing, before starting the interview and before any audio recording.)*

> "Thank you for taking part. We are conducting a student research study about AI use in software development and organizational guidance. We are interested in general practices and views, not confidential company details. Please focus on general workplace practices and experiences. There is no need to mention specific individuals, organizations, or sensitive internal information.
>
> Your responses will be anonymized in our research notes and report. Participation is voluntary; you may skip any question or stop the interview at any time without any consequence. The interview is expected to take about 20–30 minutes. Please do not share any actual source code, credentials, customer data, or confidential company information.
>
> With your permission, I would like to take written notes, and, if you agree, record audio for transcription. The recording will be deleted after anonymized transcription."

**Before beginning, confirm:**

- [ ] The participant understands the purpose of the study.
- [ ] The participant understands that participation is voluntary and that they may skip questions or stop.
- [ ] The participant agrees to take part in the interview.

| Consent item | Response |
| :--- | :--- |
| Consent to participate | [ ] Yes  [ ] No |
| Permission to take written notes | [ ] Yes  [ ] No |
| Permission to audio-record (optional) | [ ] Yes  [ ] No  [ ] Recording will not be used |

*If consent is not given, thank the participant and end the session.*

---

## Interview Questions

### Q1. Does your organization have rules or guidelines about using AI tools for software development? *(Theme 1: Policy clarity, ~4 min)*

**Optional follow-up questions:**
- How are these rules communicated to developers?
- Are the rules written, informal, or both?
- What happens if there are no clear rules?
- **[Local probe]** How confident are you that developers on the ground clearly understand what is permitted versus prohibited?

**Interview notes:**

&nbsp;

&nbsp;

&nbsp;

---

### Q2. Which AI tools are approved or provided for developers in your organization? *(Theme 2: Tool access and barriers, ~5 min)*

**Optional follow-up questions:**
- How are tools reviewed and approved?
- What makes it difficult to obtain suitable tools, if anything?
- What can developers do when an approved tool is not available?
- **[Local probe]** To what extent do internal approval delays, budget limits, **foreign-exchange (FX) shortages**, or **international payment-card restrictions** affect your ability to buy enterprise AI licenses?

**Interview notes:**

&nbsp;

&nbsp;

&nbsp;

---

### Q3. What do you think leads developers to use AI tools that have not been officially approved? *(Theme 2: Drivers of workarounds, ~4 min)*

**Optional follow-up questions:**
- Do deadlines or workload play a role?
- Do developers find some external tools more useful or easier to access?
- How does management become aware of these practices?
  *(Prompt if needed: informal observation, code reviews, system logs, network monitoring.)*

**Interview notes:**

&nbsp;

&nbsp;

&nbsp;

---

### Q4. What concerns does your organization have about information developers may share with AI tools? *(Theme 3: Outgoing data-exposure risk, ~5 min)*

**Optional follow-up questions:**
- Are source code, database information, logs, or customer information *(such as names, phone numbers, or account details — pilot revision REV-02)* treated differently?
- What guidance is given about sharing work information?
- What should a developer do when unsure whether information can be shared?
- **[Local probe]** Do developers have isolated test environments with synthetic (fake) data, or do they sometimes troubleshoot using real production logs or customer data?
- **[Local probe]** Are you aware of informal habits developers use on their own, such as removing company names, customer details, or API keys before prompting an AI tool? Is that a helpful stopgap, or does it leave blind spots?
- **[Local probe, optional]** Do Ethiopian data protection rules (e.g., *Personal Data Protection Proclamation No. 1321/2024*, cross-border transfer and customer data) or cybersecurity rules (e.g., *Critical Infrastructure Cybersecurity Protection Proclamation No. 1426/2026*) influence your organization's stance on external AI tools?
- **[Local probe, banking/fintech participants only]** How do *National Bank of Ethiopia Directive No. SBB/83/2022* (IT risk management and third-party oversight) shape your rules on developer AI use?

**Interview notes:**

&nbsp;

&nbsp;

&nbsp;

---

### Q5. How does your organization ensure that AI-generated code is checked before it is used? *(Theme 3: Incoming code risk, ~3 min)*

**Optional follow-up questions:**
- Who is expected to review or test the code?
- Are normal code review and security testing procedures followed?
- What makes checking AI-generated code challenging?

**Interview notes:**

&nbsp;

&nbsp;

&nbsp;

---

### Q6. Are there safeguards for AI tools or plugins that can access project files or perform actions? *(Theme 4: Safeguards for agentic tools, ~3 min)*

**Optional follow-up questions:**
- Are permissions or access levels limited?
- How are these tools assessed before use?
- Are there safeguards you would like to introduce?
- **[Local probe]** Do you use network/proxy restrictions, data loss prevention (DLP), or enterprise AI accounts with data-retention opt-outs? How effective are they in practice?

**Interview notes:**

&nbsp;

&nbsp;

&nbsp;

---

### Q7. How well do developers' day-to-day AI practices match the organization's expectations? *(Theme 4: Gap between policy and practice, ~3 min)*

**Optional follow-up questions:**
- Where do misunderstandings or differences occur?
- How could communication between developers and management improve?
- What practical changes would you recommend for safer AI use?
  *(If time allows, ask for the single most important change: clearer guidelines, an approved enterprise tool, or developer training.)*

**Interview notes:**

&nbsp;

&nbsp;

&nbsp;

---

## Closing Question

**Is there anything else about AI use or AI governance in software development that you think is important for this study?**

**Additional notes:**

&nbsp;

&nbsp;

**Optional:** If your organization has any **non-confidential** IT or AI usage guidelines that can be shared for background context, would you be willing to share a copy?  [ ] Yes  [ ] No

---

## Closing Statement

> "Thank you for your time and for sharing your views. Your contribution will help us understand AI use and governance in software development teams."

---

## Suggested Time Plan

| Segment | Minutes |
| :--- | :---: |
| Opening statement and consent | 2 |
| Q1 Policy clarity | 4 |
| Q2 Tool access and barriers | 5 |
| Q3 Drivers of unapproved use | 4 |
| Q4 Information-sharing concerns | 5 |
| Q5 Checking AI-generated code | 3 |
| Q6 Safeguards for agentic tools | 3 |
| Q7 Practice vs. expectations | 3 |
| Closing question and statement | 1 |
| **Total** | **30** |

*If running over, skip the [Local probe] items first.*

---

## Question-to-Research-Objective and RQ Mapping

| Question(s) | Qualitative Theme / Topic | Research Question(s) | Specific Objective(s) | Source / Adaptation Status | Validation Flag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Q1** | Theme 1: Policy clarity | **RQ3** (contextualizes **RQ2**) | **Objective 3** (contextualizes **Obj 2**) | Adapted from Shadow IT governance and policy clarity literature (Haag et al., 2019; Ferede et al., 2026) | **Yes**: check the perception-vs-reality probe |
| **Q2** | Theme 2: Tool access, approval, and payment/FX barriers | **RQ3** (contextualizes **RQ2**) | **Objective 3** (contextualizes **Obj 2**) | Core question adapted from organizational tool obstruction (Alter, 2014; Ferneley & Sobreperez, 2006); FX probe newly developed for the Addis Ababa context | **Yes**: confirm comfort discussing FX and procurement barriers |
| **Q3** | Theme 2: Drivers of workarounds and management visibility | **RQ3** (contextualizes **RQ1–RQ2**) | **Objective 3** (contextualizes **Obj 1–2**) | Adapted from Shadow IT visibility and workaround driver framing (Alter, 2014; Haag et al., 2019) | **Yes**: check monitoring/log prompt specificity |
| **Q4** | Theme 3: Outgoing data exposure, informal habits, regulatory context | **RQ3** | **Objective 3** | Core question adapted from outgoing-leak studies (Shunmugasundaram et al., 2026); informal-habit probe mirrors developer questionnaire `Q12`; regulatory probes newly developed for Ethiopian regulations | **Yes**: verify PII examples, regulatory applicability for non-fintech firms, and alignment with `Q10–Q12` of the questionnaire |
| **Q5** | Theme 3: Incoming AI-generated code risk | **RQ3** | **Objective 3** | Adapted from insecure AI code studies (Pearce et al., 2022; Perry et al., 2023) | Pilot clarity check; side-by-side with questionnaire `Q20` |
| **Q6** | Theme 4: Safeguards for agentic tools and plugins | **RQ3** | **Objective 3** | Adapted from IS/Shadow IT control mechanisms and AI autonomy (Haag & Eckhardt, 2017; Berente et al., 2021; Shunmugasundaram et al., 2026) | Side-by-side with questionnaire `Q13` |
| **Q7** | Theme 4: Practice-vs-expectation gap and recommendations | **RQ3** | **Objective 3** | Adapted from Shadow IT workaround and governance framing (Alter, 2014; Haag et al., 2019) | Side-by-side with questionnaire `Q14–Q18`, `Q21` |
| **Closing** | Additional input and secondary document request | **RQ3** | **Objective 3** | Newly developed per approved proposal secondary-data plan | No |

---

## Validation and Administration Summary

This guide was pilot-tested on December 10, 2026 with three senior software engineering students acting as manager proxies (18 minutes; verbal clarifications to Q3 monitoring prompts and Q4 local PII examples logged in [pilot-study-summary.md](../../pilot-study/pilot-study-summary.md) and [revision-log.md](../../pilot-study/revision-log.md)). It was administered to `n = 3` technology leaders (`P01`–`P03`, December 8, 10, and 11, 2026; anonymized notes archived in `data/raw/interviews/PO1.pdf`–`PO3.pdf`):

1. **Administered scope:** Interviews used the 7 core questions in [management-interview-guide.pdf](management-interview-guide.pdf) together with the pilot-revised Q3/Q4 verbal prompts. The separate `[Local probe]` regulatory sub-probes listed above were not asked as standalone questions; however, `P02` (Proclamation No. 1321/2024) and `P03` (NBE directives) raised regulatory compliance unprompted (`analysis/analysis-plan.md` D8).
2. **Data format & confidentiality:** Participants gave verbal consent to participate and to note-taking; no audio was recorded, and no secondary company IT/security guidelines were obtained (`analysis/analysis-plan.md` D9).
3. **Citation verification:** All proclamation, directive, and literature citations were verified against primary sources in [references.md](../../references/references.md).

---

## References (APA 7th Edition)

* Alter, S. (2014). Theory of workarounds. *Communications of the Association for Information Systems*, *34*, Article 55, 1041–1066. https://doi.org/10.17705/1CAIS.03455
* Berente, N., Gu, B., Recker, J., & Santhanam, R. (2021). Managing artificial intelligence. *MIS Quarterly*, *45*(3), 1433–1450. https://doi.org/10.25300/MISQ/2021/16274
* Federal Democratic Republic of Ethiopia [FDRE]. (2024). *Personal Data Protection Proclamation No. 1321/2024*. Federal Negarit Gazette.
* Federal Democratic Republic of Ethiopia [FDRE]. (2026). *Critical Infrastructure Cybersecurity Protection Proclamation No. 1426/2026*. Federal Negarit Gazette.
* Ferede, D. M., Shin, S. I., Thomas, D., Hailemariam, G., & Negash, S. (2026). AI in Ethiopia: Progress analysis technique and recommendations for implementing sustainable development. *Communications of the Association for Information Systems*, *58*, 1289–1319. https://doi.org/10.17705/1CAIS.05857
* Ferneley, E. H., & Sobreperez, P. (2006). Resist, comply or workaround? An examination of different facets of user engagement with information systems. *European Journal of Information Systems*, *15*(4), 345–356. https://doi.org/10.1057/palgrave.ejis.3000629
* Haag, S., & Eckhardt, A. (2017). Shadow IT. *Business & Information Systems Engineering*, *59*(6), 469–473. https://doi.org/10.1007/s12599-017-0497-x
* Haag, S., Eckhardt, A., & Schwarz, A. (2019). The acceptance of justifications among shadow IT users and nonusers—An empirical analysis. *Information & Management*, *56*(5), 731–741. https://doi.org/10.1016/j.im.2018.11.006
* National Bank of Ethiopia [NBE]. (2022). *Requirements for Information Technology (IT) Management of Banks Directive No. SBB/83/2022*. National Bank of Ethiopia.
* Pearce, H., Ahmad, B., Tan, B., Dolan-Gavitt, B., & Karri, R. (2022). Asleep at the keyboard? Assessing the security of GitHub Copilot's code contributions. In *2022 IEEE Symposium on Security and Privacy (SP)* (pp. 754–768). IEEE. https://doi.org/10.1109/SP46214.2022.9833571
* Perry, N., Srivastava, M., Kumar, D., & Boneh, D. (2023). Do users write more insecure code with AI assistants? In *Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security* (pp. 2785–2799). ACM. https://doi.org/10.1145/3576915.3623157
* Shunmugasundaram, M., Gangadharan, S., Dave, R., Kala, S., & Michael, O. P. (2026). Shadow AI as the new Shadow IT: Governance blind spots in autonomous enterprise systems. *EDPACS*. Advance online publication. https://doi.org/10.1080/07366981.2026.2679653
