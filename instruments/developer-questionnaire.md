# Developer Questionnaire (Draft)

**Project:** Shadow AI in Software Development: Organizational Governance and Developer Workarounds in Addis Ababa  
**Target Population:** Professional software developers in local software companies, fintech teams, and organizational IT departments in Addis Ababa, Ethiopia  
**Target Sample Size:** 25–35 developers across 3–5 organizations or technology teams (purposive and snowball sampling)  
**Estimated Completion Time:** 10–15 minutes  
**Format:** Anonymous structured questionnaire (multiple-choice and 5-point Likert-scale items)

---

## Participant Information and Informed Consent

**Purpose of the Study:**  
You are invited to participate in an academic research study examining how software developers in Addis Ababa use AI coding tools, the workplace factors that influence their tool choices, and how developers manage data privacy and security risks.

**Voluntary Participation and Right to Withdraw:**  
Your participation is completely voluntary. You may skip any question you prefer not to answer or stop completing the questionnaire at any time prior to submission without any penalty or negative consequence.

**Strict Anonymity and Data Protection:**  
This questionnaire is **strictly anonymous**. We do **not** collect your name, email address, phone number, IP address, employer name, or specific project names. All responses will be analyzed in aggregate and stored securely in anonymized form for academic research purposes only.

**Important Data-Minimization Reminder:**  
**Do NOT enter, paste, or share any actual source code, API keys, passwords, credentials, customer data, or confidential company information** anywhere in this questionnaire.

**Consent Confirmation:**
* **Q0.** I have read and understood the information above, and I voluntarily agree to participate in this anonymous study.
  * ( ) Yes, I consent to participate *(Proceed to Section A)*
  * ( ) No, I do not consent *(End of survey — thank you for your time)*

---

## Section A: Screening and Anonymous Background

*Note on Anonymity: These questions verify eligibility and describe the sample in broad categories only.*

* **S1.** Are you currently working as a software developer (or in a role where software development is a primary responsibility) in Addis Ababa, Ethiopia?
  * ( ) Yes
  * ( ) No *(Screen out — thank respondent and end survey)*

* **S2.** Which category best describes your current organization or team?
  * ( ) Local software development company
  * ( ) Fintech company or fintech engineering team
  * ( ) Organizational IT department (e.g., bank, enterprise, NGO, or public institution)
  * ( ) Other technology team in Addis Ababa
  * ( ) None of the above *(Screen out — thank respondent and end survey)*

* **S3.** How many months/years of professional software development work experience do you have? **[Validation Flag — Eligibility Cutoff]**
  * ( ) Less than 6 months *(Screen out)*
  * ( ) 6 to 11 months *(Eligibility pending final team confirmation of 6- vs. 12-month cutoff)*
  * ( ) 12 to 23 months
  * ( ) 2 to 5 years
  * ( ) More than 5 years

* **S4.** What is your primary area of software development? *(Select one)*
  * ( ) Backend development
  * ( ) Frontend development
  * ( ) Full-stack development
  * ( ) Mobile application development
  * ( ) DevOps / Cloud / Platform engineering
  * ( ) Other software engineering role

* **S5.** Approximately how many software developers work in your immediate engineering team or department?
  * ( ) 1–5 developers
  * ( ) 6–15 developers
  * ( ) 16–30 developers
  * ( ) More than 30 developers

---

## Section B: AI Tool Usage and Approval Status (Measurement Area 1)

*Definition: For this survey, **"unapproved AI coding tools"** (Shadow AI) refers to AI chatbots, IDE plugins, or coding assistants used for work tasks without explicit organizational approval or outside official IT guidelines.*

* **B1.** Over the past 3 months, how often have you used any AI coding tools (approved or unapproved) for your work tasks?
  * ( ) 1 = Never *(If Never, skip B2–B4, Section C, and Section D, or mark N/A as instructed, and continue to Section E)*
  * ( ) 2 = Rarely (less than once a week)
  * ( ) 3 = Sometimes (1–2 times a week)
  * ( ) 4 = Often (most workdays)
  * ( ) 5 = Always (multiple times daily)

* **B2.** Which types of AI coding tools have you used for work tasks in the past 3 months? *(Select all that apply)*
  * [ ] Free consumer web-based AI chat tools (e.g., free tiers of ChatGPT, Claude, Gemini)
  * [ ] Personally paid consumer AI subscriptions
  * [ ] Company-approved / company-provided enterprise AI tools
  * [ ] Unapproved IDE AI plugins or coding extensions (e.g., autocomplete, inline chat, or agentic plugins)
  * [ ] Local or self-hosted open-weight models
  * [ ] Other AI coding tools
  * [ ] None

* **B3.** What is the official approval status of the AI coding tools you use most frequently for work? *(Select one)*
  * ( ) All AI tools I use are officially approved or provided by my organization
  * ( ) I use a mix of company-approved tools and unapproved personal/free tools
  * ( ) None of the AI tools I use are officially approved (I rely on personal or free tools)
  * ( ) I am unsure whether the AI tools I use are officially approved
  * ( ) Not applicable — I do not use AI coding tools for work

* **B4.** If you use unapproved AI coding tools for work, what is your primary reason? *(Select all that apply)*
  * [ ] My organization does not provide an approved AI coding tool
  * [ ] Approved tools are too limited or less capable than unapproved alternatives
  * [ ] Formal approval or procurement takes too long
  * [ ] There are no clear rules stating which tools are allowed
  * [ ] Faster task completion under tight deadlines
  * [ ] Not applicable — I only use approved tools / I do not use AI tools

---

## Section C: Level of Tool Access (Measurement Area 3)

* **C1.** What is the **highest level of project access** you grant to **unapproved** AI coding tools in your work? *(Select one)*
  * ( ) Web-based chat only (I manually copy and paste small snippets)
  * ( ) IDE plugin with read-only access to the currently open file
  * ( ) IDE plugin or assistant with read access across the local project repository
  * ( ) IDE plugin or CLI agent that can edit project files and/or execute terminal commands
  * ( ) Not applicable — I do not use unapproved AI tools

*For **C2–C3**, indicate how frequently you use each access mode for work tasks without explicit IT approval:*  
*(Scale: 1 = Never, 2 = Rarely, 3 = Sometimes, 4 = Often, 5 = Always)*

| Item | Statement | 1 (Never) | 2 (Rarely) | 3 (Sometimes) | 4 (Often) | 5 (Always) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **C2** | I use external web-based AI chat interfaces (manual copy/paste) for work coding tasks without formal IT approval. | ( ) | ( ) | ( ) | ( ) | ( ) |
| **C3** | I use unapproved IDE AI plugins or CLI agents that automatically read local project files or run terminal commands. | ( ) | ( ) | ( ) | ( ) | ( ) |

---

## Section D: Information-Sharing Sensitivity (Measurement Area 2)

*Reminder: Do NOT provide any actual code, credentials, or company details. Answer based on your typical habits over the past 3 months when using **unapproved** AI tools for work.*  
*(Scale: 1 = Never, 2 = Rarely, 3 = Sometimes, 4 = Often, 5 = Always)*

| Item | When using unapproved AI tools for work, how often do you include or share... | 1 (Never) | 2 (Rarely) | 3 (Sometimes) | 4 (Often) | 5 (Always) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **D1** | General programming syntax, public library usage, or abstract algorithm questions (no company-specific logic). | ( ) | ( ) | ( ) | ( ) | ( ) |
| **D2** | Private or proprietary company source code snippets or internal business logic. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **D3** | Internal database schemas, table structures, or system architecture details. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **D4** | Production error logs or sample payloads containing customer or user details (e.g., names, phone numbers, account details). **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **D5** | API keys, access tokens, passwords, or internal configuration secrets (even temporarily or accidentally). **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |

---

## Section E: AI Policy Clarity (Measurement Area 4)

* **E1.** Does your organization currently have a formal written policy or guideline covering the use of AI coding tools? *(Select one)*
  * ( ) Yes, and it has been clearly communicated to developers
  * ( ) Yes, a policy exists, but it is vague or rarely communicated
  * ( ) No, there is no formal AI usage policy
  * ( ) I do not know whether a policy exists

*For **E2–E4**, indicate your level of agreement with each statement:*  
*(Scale: 1 = Strongly Disagree, 2 = Disagree, 3 = Neutral, 4 = Agree, 5 = Strongly Agree)*

| Item | Statement | 1 (Strongly Disagree) | 2 (Disagree) | 3 (Neutral) | 4 (Agree) | 5 (Strongly Agree) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **E2** | My organization's rules on which AI coding tools are permitted or prohibited are clear to me. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **E3** | My organization clearly defines what types of work data (e.g., source code, customer data) may or may not be shared with external AI tools. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **E4** | Management actively communicates and updates guidelines on safe AI tool usage. | ( ) | ( ) | ( ) | ( ) | ( ) |

---

## Section F: Access to Approved AI Tools and Payment/FX Barriers (Measurement Area 5)

*For **F1–F4**, indicate your level of agreement with each statement:*  
*(Scale: 1 = Strongly Disagree, 2 = Disagree, 3 = Neutral, 4 = Agree, 5 = Strongly Agree)*

| Item | Statement | 1 (Strongly Disagree) | 2 (Disagree) | 3 (Neutral) | 4 (Agree) | 5 (Strongly Agree) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **F1** | My organization provides me with access to approved, privacy-protected AI coding tools for my work. | ( ) | ( ) | ( ) | ( ) | ( ) |
| **F2** | Requesting official approval or licensing for an AI coding tool in my organization is slow or overly bureaucratic. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **F3** | Foreign-exchange (FX) shortages or international payment-card restrictions make it difficult to pay for approved or enterprise AI tools. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **F4** | Limited access to approved AI tools pushes me to use free consumer AI tools as workarounds. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |

* **F5.** What is the **single biggest barrier** to using company-approved AI coding tools in your workplace? *(Select one)*
  * ( ) No barrier — my organization already provides approved AI tools
  * ( ) Slow internal IT or procurement approval procedures
  * ( ) Foreign-exchange (FX) shortages or international payment-card restrictions
  * ( ) Budget or licensing cost constraints
  * ( ) Management prohibits AI tools altogether
  * ( ) I am unaware of any process to request approved AI tools

---

## Section G: Workload Pressure and Perceived Productivity Benefits (Measurement Area 6)

*For **G1–G6**, indicate your level of agreement with each statement:*  
*(Scale: 1 = Strongly Disagree, 2 = Disagree, 3 = Neutral, 4 = Agree, 5 = Strongly Agree)*

| Item | Statement | 1 (Strongly Disagree) | 2 (Disagree) | 3 (Neutral) | 4 (Agree) | 5 (Strongly Agree) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **G1** | Tight project deadlines frequently pressure me to find faster ways to complete coding tasks. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **G2** | My current workload makes it difficult to deliver tasks on time without using AI coding assistants. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **G3** | The lack of isolated test environments or synthetic (fake) test data increases pressure to debug directly with real data or logs. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **G4** | Using AI coding tools significantly increases my coding speed and task completion. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **G5** | AI coding tools help me solve complex debugging or refactoring problems more effectively than working without them. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **G6** | The productivity benefits of AI coding tools justify using unapproved tools when approved alternatives are unavailable. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |

---

## Section H: Risk Perceptions and Informal Safety Habits (Measurement Area 7)

*For **H1–H2**, indicate your level of agreement with each statement:*  
*(Scale: 1 = Strongly Disagree, 2 = Disagree, 3 = Neutral, 4 = Agree, 5 = Strongly Agree)*

| Item | Statement | 1 (Strongly Disagree) | 2 (Disagree) | 3 (Neutral) | 4 (Agree) | 5 (Strongly Agree) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **H1** | Sharing private source code or customer data with free external AI tools creates serious security or legal risks for my organization. | ( ) | ( ) | ( ) | ( ) | ( ) |
| **H2** | Code generated by AI tools often contains security vulnerabilities or subtle bugs if not carefully verified. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |

*For **H3–H6**, indicate how often you practice each habit when using AI coding tools:*  
*(Scale: 1 = Never, 2 = Rarely, 3 = Sometimes, 4 = Often, 5 = Always)*

| Item | Statement | 1 (Never) | 2 (Rarely) | 3 (Sometimes) | 4 (Often) | 5 (Always) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **H3** | Before pasting prompts into an external AI tool, I manually remove or mask company names, client names, or personal identifiers. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **H4** | Before pasting prompts into an external AI tool, I manually remove or mask API keys, passwords, or database credentials. **[Validation Flag]** | ( ) | ( ) | ( ) | ( ) | ( ) |
| **H5** | Before pasting code into an external AI tool, I replace proprietary logic or real data with generic placeholder examples. | ( ) | ( ) | ( ) | ( ) | ( ) |
| **H6** | I manually review and test AI-generated code for security vulnerabilities before integrating it into project codebases. | ( ) | ( ) | ( ) | ( ) | ( ) |

---

## Question-to-Research-Objective and RQ Mapping

| Item(s) | Measurement Area | Research Question(s) | Specific Objective(s) | Source / Adaptation Status | Validation Flag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Q0, S1–S5** | Consent, Screening, & Anonymous Demographics | Eligibility & Sample Description | Supports Objectives 1–3 | Newly developed per approved proposal inclusion criteria & ethics plan | **Yes** — Confirm 6- vs. 12-month experience cutoff (`S3`) before deployment |
| **B1–B4** | 1. AI Tool Usage & Approval Status | **RQ1**, **RQ3** | **Objective 1**, **Objective 3** | Adapted from Shadow IT usage & approval concepts (Haag & Eckhardt, 2017; Shunmugasundaram et al., 2026) | Pilot clarity check |
| **C1–C3** | 3. Level of Tool Access | **RQ1**, **RQ3** | **Objective 1**, **Objective 3** | Adapted from AI autonomy & tool-access framing (Berente et al., 2021; Shunmugasundaram et al., 2026) | Pilot clarity check |
| **D1–D5** | 2. Information-Sharing Sensitivity | **RQ1** (descriptive), **RQ2** (outcome variable) | **Objective 1**, **Objective 2** | Contextualized from Shadow IT data-exposure & AI prompt-leakage literature (Shunmugasundaram et al., 2026; Haag et al., 2019) | **Yes** — Validate `D2–D5` composite scoring & Cronbach's alpha for Spearman's correlation (`D1` = baseline) |
| **E1–E4** | 4. AI Policy Clarity | **RQ2** (predictor), **RQ3** (comparison) | **Objective 2**, **Objective 3** | Adapted from Shadow IT policy/governance clarity constructs (Haag et al., 2019; Ferede et al., 2026) | **Yes** — Validate `E2–E4` multi-item scale reliability |
| **F1–F5** | 5. Access to Approved AI Tools & Payment/FX Barriers | **RQ2** (predictor), **RQ3** (comparison) | **Objective 2**, **Objective 3** | `F1, F2, F4` adapted from Theory of Workarounds / tool obstruction (Alter, 2014; Ferneley & Sobreperez, 2006); `F3, F5` newly developed for Addis Ababa FX/procurement context | **Yes** — Validate `F1–F4` scale & local FX wording (`F3`) |
| **G1–G6** | 6. Workload Pressure & Perceived Productivity Benefits | **RQ2** (predictors) | **Objective 2** | `G1–G2, G4–G6` adapted from Shadow IT deadline pressure & workaround benefit drivers (Haag et al., 2019; Alter, 2014); `G3` newly developed for local test-data context | **Yes** — Validate `G1–G3` (Workload) and `G4–G6` (Productivity) sub-scales separately |
| **H1–H6** | 7. Risk Perceptions & Informal Safety Habits | **RQ3** (developer perspective) | **Objective 3** | `H1–H2` adapted from outgoing leak & insecure AI code studies (Pearce et al., 2022; Perry et al., 2023; Shunmugasundaram et al., 2026); `H3–H6` newly developed for informal prompt-cleaning habits | **Yes** — Pilot clarity & `H3–H5` reliability check |

---

## Validation and Pre-Testing Notes (Draft Status)

This instrument is a **draft** and has **not** been piloted, validated, or administered. Before full data collection (`n` = 25–35), the following steps are required per the approved research design:
1. **Peer Pilot Testing (3–5 peers):** Verify question wording, skip logic (`B1`), local terminology (e.g., FX/payment cards in `F3`, customer PII examples in `D4`), and completion time (target 10–15 minutes).
2. **Experience Cutoff Finalization:** Confirm whether `S3` ("6 to 11 months") is included or excluded based on the team's final decision on the 6- vs. 12-month threshold.
3. **Construct & Reliability Validation:** Because items were adapted from general Shadow IT/workaround constructs and contextualized for AI coding tools in Addis Ababa rather than copied verbatim from a single pre-validated AI scale, check internal consistency (e.g., Cronbach's alpha) during pilot/initial analysis and document composite scoring rules for Spearman's rank correlation (`D2–D5`, `E2–E4`, `F1–F4`, `G1–G3`, `G4–G6`).

---

## References (APA 7th Edition)

* Alter, S. (2014). Theory of workarounds. *Communications of the Association for Information Systems*, *34*(1), 1041–1066.
* Berente, N., Gu, B., Recker, J., & Santhanam, R. (2021). Managing artificial intelligence. *MIS Quarterly*, *45*(3), 1433–1450.
* Ferede, T., et al. (2026). *(As cited in the approved research proposal regarding AI adoption, infrastructure, and institutional policy gaps in Ethiopia).*
* Ferneley, E. H., & Sobreperez, P. (2006). Resist, comply or workaround? An examination of different facets of user engagement with information systems. *European Journal of Information Systems*, *15*(4), 345–356.
* Haag, S., & Eckhardt, A. (2017). Shadow IT. *Business & Information Systems Engineering*, *59*(6), 469–473.
* Haag, S., Eckhardt, A., & Bozoyan, C. (2019). Are shadow system users the better IS users? Insights of a lab experiment. *Computers & Security* / *Information Systems* *(as cited in approved proposal)*.
* Pearce, H., Ahmad, B., Tan, B., Dolan-Gavitt, B., & Karri, R. (2022). Asleep at the keyboard? Assessing the security of GitHub Copilot's code contributions. *2022 IEEE Symposium on Security and Privacy (SP)*, 754–768.
* Perry, N., Srivastava, M., Kumar, D., & Boneh, D. (2023). Do users write more insecure code with AI assistants? *Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security (CCS)*, 2785–2799.
* Shunmugasundaram, et al. (2026). *(As cited in the approved research proposal regarding Shadow AI definitions, outgoing data leaks, and autonomous coding tools).*
