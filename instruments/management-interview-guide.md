# Management Semi-Structured Interview Guide (Draft)

**Project:** Shadow AI in Software Development: Organizational Governance and Developer Workarounds in Addis Ababa  
**Target Population:** Team leads, senior engineers, and IT/security managers in local software companies, fintech teams, and organizational IT departments in Addis Ababa, Ethiopia  
**Target Sample Size:** 4–6 participants (purposive sampling)  
**Target Duration:** 20–30 minutes  
**Format:** Semi-structured interview (core open-ended questions with follow-up probes)

---

## Interviewer Preparation & Ethical Protocol

1. **Anonymization:** Assign each participant a pseudonym/code (e.g., `MGR-01`). Do **not** record personal names, employer names, actual source code, credentials, or confidential system configurations in the transcript or final dataset.
2. **Secondary Document Request (Optional):** Where appropriate and non-confidential, ask at the end whether the organization has a shareable, non-confidential IT or AI usage guideline for secondary context.
3. **Pacing:** Keep the interview focused within **20–30 minutes** by using the follow-up probes selectively based on the participant's role (e.g., team lead vs. IT/security manager).

---

## Participant Information and Informed Consent Script

*(Read aloud or provide in writing before starting the interview and before any audio recording.)*

> **Consent Script:**  
> "Thank you for taking the time to speak with me today. We are conducting an academic research study on how software development teams in Addis Ababa govern and use AI coding tools, including the practical challenges of tool access, data protection, and security safeguards.  
>  
> This interview will take approximately 20 to 30 minutes. Your participation is completely voluntary. You may decline to answer any question or stop the interview at any point without any consequence.  
>  
> All interview notes and transcripts will be **anonymized** prior to analysis—neither your name nor your organization's name will appear in our dataset, analysis, or final report. Please do **not** share any actual source code, credentials, customer data, or confidential company secrets during our conversation.  
>  
> With your permission, I would like to take notes [and/or record audio for transcription, which will be deleted after anonymized transcription].  
>  
> 1. Do you understand this information and voluntarily agree to participate?  
> 2. Do you consent to [audio recording / written note-taking]?"

* **Consent Recorded:** [ ] Yes, verbal/written consent obtained &nbsp;&nbsp; [ ] Recording permitted &nbsp;&nbsp; [ ] Notes only

---

## Section 1: Role Context & Developer AI Usage Overview (2–3 minutes)

* **Q1.** Could you briefly describe your role and your responsibilities regarding software development workflows, team oversight, or IT/security governance? *(Keep description general; avoid naming the organization.)*
  * *Follow-up:* Approximately how many developers or engineering teams do you oversee or support?

* **Q2.** From your perspective, how are developers on your team(s) currently using AI coding tools (such as web-based AI chatbots or IDE coding plugins) in their day-to-day work? **[Validation Flag]**
  * *Follow-up 2a:* What do you think primarily motivates developers to use unapproved or personal AI tools rather than waiting for official tools (e.g., deadlines, productivity, lack of alternatives)?
  * *Follow-up 2b:* How does management or IT typically become aware of unapproved AI tool usage (e.g., informal observation, code reviews, system logs, or network traffic monitoring)?

---

## Section 2: Organizational AI Policies & Clarity (Theme 1 — 5–6 minutes)

* **Q3.** Does your organization currently have a formal written policy or set of guidelines covering the use of AI coding tools?
  * *Follow-up 3a:* If **yes**, what does the policy cover (e.g., approved vs. prohibited tools, restrictions on pasting source code or customer data), and how is it communicated to developers?
  * *Follow-up 3b:* If **no** or **informal**, what unwritten expectations exist, and why has a formal policy not yet been established?
  * *Follow-up 3c:* How confident are you that developers on the ground clearly understand what is permitted versus prohibited? **[Validation Flag]**

---

## Section 3: Tool Access, Purchasing, and Payment/FX Barriers (Theme 2 — 5–6 minutes)

* **Q4.** Does your organization currently provide officially approved, enterprise, or privacy-protected AI coding tools to developers?
  * *Follow-up 4a:* If **yes**, how are licenses provisioned, and do all developers have access?
  * *Follow-up 4b:* If **no** or **partially**, what are the main barriers to procuring approved AI tools for your team?
  * *Follow-up 4c (Local Context Probe):* To what extent do internal procurement/IT approval delays, budget limits, **foreign-exchange (FX) shortages**, or **international payment-card restrictions** affect your ability to purchase enterprise AI licenses? **[Validation Flag]**

---

## Section 4: Security Risks and Data Protection / Regulatory Compliance (Theme 3 — 6–8 minutes)

* **Q5.** What do you see as the biggest **outgoing data-exposure risks** if developers paste work materials into free consumer AI tools?
  * *Follow-up 5a:* Specifically, how concerned are you about developers sharing (i) private source code or business logic, (ii) database schemas, (iii) API keys/credentials, or (iv) production error logs containing customer information (such as names, phone numbers, or account details)? **[Validation Flag]**
  * *Follow-up 5b:* Do developers have access to isolated test environments with synthetic (fake) data, or do they sometimes troubleshoot using real production logs or customer data?

* **Q6.** On the **incoming code** side, what risks do you associate with developers copying AI-generated code into production projects?
  * *Follow-up 6a:* Have you observed or worried about unverified AI-generated code introducing security vulnerabilities, hidden bugs, or maintenance issues?
  * *Follow-up 6b:* How do you view newer IDE plugins or agentic tools that can automatically read local project files or execute terminal commands?

* **Q7.** How do Ethiopian data protection and cybersecurity regulations influence your organization's stance on external AI tools? **[Validation Flag]**
  * *Follow-up 7a:* Are you familiar with or currently aligning practices with the *Personal Data Protection Proclamation No. 1321/2024* (e.g., cross-border data transfer/customer PII rules) or the *Critical Infrastructure Cybersecurity Protection Proclamation No. 1426/2026*?
  * *Follow-up 7b (For banking/fintech participants):* How does the *National Bank of Ethiopia (NBE) Directive No. SBB/83/2022* (IT risk management and third-party oversight) shape your rules on developer AI use?

---

## Section 5: Existing Formal and Informal Safeguards (Theme 4 — 5–6 minutes)

* **Q8.** What **formal technical or administrative safeguards** does your organization currently have in place to manage AI-related risks?
  * *Follow-up 8a:* For example, do you use network/proxy restrictions, Data Loss Prevention (DLP), mandatory security/code reviews, or enterprise AI accounts with data-retention opt-outs?
  * *Follow-up 8b:* How effective do you think these formal safeguards are in practice?

* **Q9.** Are you aware of any **informal safety habits** developers use on their own (for example, manually removing company names, customer details, or API keys before prompting external AI tools)? **[Validation Flag]**
  * *Follow-up 9a:* Do you view informal prompt-cleaning as a helpful stopgap, or does it still leave unacceptable blind spots for the organization?
  * *Follow-up 9b:* Looking ahead, what single practical change (e.g., clearer guidelines, an approved enterprise tool, or developer training) would most improve AI governance in your organization?

---

## Closing (1 minute)

* **Q10.** Is there anything else about AI tool governance, developer workarounds, or security safeguards in Addis Ababa software teams that we haven't covered?
* *(Optional)* If your organization has any **non-confidential** IT or AI usage guidelines that can be shared for background context, would you be willing to share a copy?

---

## Question-to-Research-Objective and RQ Mapping

| Question(s) | Qualitative Theme / Topic | Research Question(s) | Specific Objective(s) | Source / Adaptation Status | Validation Flag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Q1–Q2** | Role Context & Perceived Developer AI Use / Drivers | **RQ3** (contextualizes **RQ1–RQ2**) | **Objective 3** (contextualizes **Obj 1–2**) | Adapted from Shadow IT visibility & workaround driver framing (Alter, 2014; Haag et al., 2019) | **Yes** — Check probe specificity for monitoring/logs (`Q2b`) |
| **Q3** | Theme 1: Policy Clarity | **RQ3** (contextualizes **RQ2**) | **Objective 3** (contextualizes **Obj 2**) | Adapted from Shadow IT governance & policy clarity literature (Haag et al., 2019; Ferede et al., 2026) | **Yes** — Verify clarity of `Q3c` perception vs. reality probe |
| **Q4** | Theme 2: Tool Access and Payment Barriers | **RQ3** (contextualizes **RQ2**) | **Objective 3** (contextualizes **Obj 2**) | `Q4–Q4b` adapted from organizational tool obstruction/workarounds (Alter, 2014; Ferneley & Sobreperez, 2006); `Q4c` newly developed for Addis Ababa FX/payment barriers | **Yes** — Confirm sensitivity/comfort discussing FX & procurement barriers (`Q4c`) |
| **Q5–Q7** | Theme 3: Perceived Risks & Data Protection / Compliance | **RQ3** | **Objective 3** | `Q5–Q6` adapted from outgoing leak, insecure code, & autonomous AI risk studies (Pearce et al., 2022; Perry et al., 2023; Berente et al., 2021; Shunmugasundaram et al., 2026); `Q7` newly developed for Ethiopian regulations | **Yes** — Verify PII examples (`Q5a`) & regulatory applicability across non-fintech firms (`Q7`) |
| **Q8–Q9** | Theme 4: Current Safeguards (Formal & Informal) | **RQ3** | **Objective 3** | `Q8` adapted from IS/Shadow IT control mechanisms (Haag & Eckhardt, 2017; Berente et al., 2021); `Q9` newly developed to mirror developer prompt-cleaning items (`H3–H6`) | **Yes** — Validate alignment with developer survey `H3–H6` for side-by-side integration |
| **Q10** | Closing & Optional Secondary Document Request | **RQ3** | **Objective 3** | Newly developed per approved proposal secondary data plan | No |

---

## Validation and Pre-Testing Notes (Draft Status)

This interview guide is a **draft** and has **not** been piloted, validated, or administered. Before conducting management interviews (`n` = 4–6), the following checks are recommended:
1. **Timing & Flow Check:** Pre-test the guide in a mock interview to confirm all 5 sections and priority probes fit comfortably within the **20-to-30-minute** target window.
2. **Terminology & Sensitivity Check:** Confirm that local examples (e.g., customer PII examples in `Q5a`, FX/payment-card barriers in `Q4c`, and monitoring probes in `Q2b`) are clear and do not cause reluctance among respondents.
3. **Regulatory Scope Tailoring:** Confirm skip/tailoring rules for `Q7b` (NBE Directive No. SBB/83/2022) when interviewing non-banking/non-fintech IT managers.

---

## References (APA 7th Edition)

* Alter, S. (2014). Theory of workarounds. *Communications of the Association for Information Systems*, *34*(1), 1041–1066.
* Berente, N., Gu, B., Recker, J., & Santhanam, R. (2021). Managing artificial intelligence. *MIS Quarterly*, *45*(3), 1433–1450.
* Federal Democratic Republic of Ethiopia [FDRE]. (2024). *Personal Data Protection Proclamation No. 1321/2024*.
* Federal Democratic Republic of Ethiopia [FDRE]. (2026). *Critical Infrastructure Cybersecurity Protection Proclamation No. 1426/2026*.
* Ferede, T., et al. (2026). *(As cited in the approved research proposal regarding AI adoption, infrastructure, and institutional policy gaps in Ethiopia).*
* Ferneley, E. H., & Sobreperez, P. (2006). Resist, comply or workaround? An examination of different facets of user engagement with information systems. *European Journal of Information Systems*, *15*(4), 345–356.
* Haag, S., & Eckhardt, A. (2017). Shadow IT. *Business & Information Systems Engineering*, *59*(6), 469–473.
* Haag, S., Eckhardt, A., & Bozoyan, C. (2019). Are shadow system users the better IS users? Insights of a lab experiment. *Computers & Security* / *Information Systems* *(as cited in approved proposal)*.
* National Bank of Ethiopia [NBE]. (2022). *Directive No. SBB/83/2022*.
* Pearce, H., Ahmad, B., Tan, B., Dolan-Gavitt, B., & Karri, R. (2022). Asleep at the keyboard? Assessing the security of GitHub Copilot's code contributions. *2022 IEEE Symposium on Security and Privacy (SP)*, 754–768.
* Perry, N., Srivastava, M., Kumar, D., & Boneh, D. (2023). Do users write more insecure code with AI assistants? *Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security (CCS)*, 2785–2799.
* Shunmugasundaram, et al. (2026). *(As cited in the approved research proposal regarding Shadow AI definitions, outgoing data leaks, and autonomous coding tools).*
