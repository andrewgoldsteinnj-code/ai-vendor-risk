# Mapping to Freddie Mac Guide Section 1302.8

**Status: Section 1302.8 text checked, Bulletin 2025-16 only partly read.** On 2026-12-16 the text of Section 1302.8 ("Use of artificial intelligence and machine learning", shown as effective 03/03/2026) and two of its linked FAQs were read on guide.freddiemac.com, through the project owner's browser. Of Bulletin 2025-16, only the contents list was read, which names "a governance framework for artificial intelligence and machine learning systems" with a March 3, 2026 date. The full bulletin text was not read, so its issue date and any other change it makes are not checked here. The Guide changes, so read the current text before relying on this. This is a mapping of a vendor questionnaire to the section's wording. It is not legal advice and not a claim that a vendor is compliant.

The earlier draft of this page (Dec 15) was built from news and law firm summaries. This version replaces its left column with the section's own wording, paraphrased. Where the summaries and the section differ, the section wins (see "What changed from the summaries").

## Who this questionnaire is for
Section 1302.8 puts its duties on the seller or servicer. This questionnaire is what a seller or servicer can send to an AI vendor. It helps gather evidence about the vendor side. It does not cover the seller or servicer's own policy, approval by senior management, annual policy review, audits or monitoring program.

The FAQ "Is a Seller/Servicer's governance framework required to address AI/ML used by vendors?" says the seller or servicer must have a third-party risk management program that covers the risk from a service provider's use of AI/ML, and that the AI/ML governance framework should address technologies the seller or servicer adopts and uses. So a vendor questionnaire is part of the third-party program, and the section itself does not set questions for vendors.

## What the section requires (paraphrased)
**(a) Compliance with applicable law.** A seller or servicer using AI/ML in originating or servicing Freddie Mac mortgages must follow applicable law and its purchase documents. The use is conditioned on:
- written AI/ML policies and procedures, approved by senior management (at least the CIO, CTO, CISO or CRO, or equivalents), communicated to the staff who use AI/ML, and owned by someone who reviews them at least once a year;
- prompt disclosure to Freddie Mac, on request, of the types of AI/ML used, the purpose and manner, and the safeguards for the risks.

**(b) Indemnification.** The seller or servicer indemnifies Freddie Mac against losses arising from its use of AI/ML.

**(c) Governance framework.** The seller or servicer establishes governance with: policies and practices for mapping, measuring and managing AI risk; legal and regulatory requirements understood, managed and documented; characteristics of trustworthy AI built into policy; and risk management effort set by the organization's risk tolerance. It must also: assess AI/ML for threats such as data poisoning and adversarial inputs; run regular internal and external audits; regularly monitor AI systems for performance, security breaches and biases; audit against standards such as NIST 800-53 and ISO 27001; apply segregation of duties; and document roles, responsibilities and lines of communication for mapping, measuring and managing AI risk.

The first two (c) points use wording close to NIST AI RMF GOVERN 1.1 and 1.2 as recorded in `questionnaire/nist_ai_rmf_checked.csv`. That is a resemblance in wording, not a claim about how Freddie Mac intends it.

**FAQ on scope** (read in part): AI is defined as automated tools or systems that do tasks that normally need human intelligence, including ML, and a system that automates a manual process without analyzing data or making a decision is not AI/ML for this section. At a minimum, sellers and servicers are expected to identify AI/ML that uses Freddie Mac confidential information or Protected Information, or that connects to a Freddie Mac system. The rest of that answer was cut off in the read and is not summarized here.

## Mapping
"Fit" is my judgment: **direct** (the question asks the vendor for the evidence), **partial** (it touches it), **gap** (nothing asks).

| Requirement in 1302.8 (paraphrased) | Questions | Fit | Note |
|---|---|---|---|
| (c) third-party risk covers a service provider's use of AI/ML (FAQ) | all 34 | direct | This is the questionnaire's purpose. M1, S5, G5 and X3 are closest: which models sit underneath, review of third-party models and plugins, notice of changes, fallback if a provider changes. |
| (a) policies and procedures with an owner | G1, G2 | partial | Ask about the vendor's policy, named owner and inventory. The servicer's own policy, senior management approval and yearly review are out of scope. |
| (a) disclose AI/ML types, purpose and safeguards to Freddie Mac on request | M1, M2, G2, X4 | partial | The servicer needs the vendor's help to answer: which models, a system card, an inventory, and a right to ask for evidence. |
| (c) assess for data poisoning and adversarial inputs | S2, S5, T5 | partial | Prompt injection tests, review of third-party datasets and models, defenses against hidden instructions. Nothing asks about training data poisoning directly. |
| (c) regular internal and external audits; audit against standards such as NIST 800-53 and ISO 27001 | S1, G3, X4 | partial | Independent assessment, framework certification, a yearly evidence request. Nothing asks for NIST 800-53 specifically. |
| (c) monitor AI systems for performance, security breaches and biases | M3, M4, L1, L2, M5, L3 | partial | Accuracy and bias testing, logs, version pinning and incident notice. Nothing asks how the vendor monitors output quality over time. |
| (c) legal and regulatory requirements understood, managed, documented | G4 | partial | Asks the vendor to map the laws that apply and how our use is classified. It names no mortgage rule. |
| (c) trustworthy AI characteristics built into policy | M2, M3, M4, G3 | partial | Evidence of the vendor's own practice. The section's own policy duty sits with the servicer. |
| (c) segregation of duties; documented roles and lines of communication | T3, T4, G1 | partial | Human approval of high-impact actions, separate agent identity, a named owner. The servicer's internal roles are out of scope. |
| (b) indemnification | none | gap | A duty of the seller or servicer toward Freddie Mac. A vendor contract term may matter, but it is not a question a vendor answers yes or no. Needs counsel. |

## Questions with no direct requirement in the section
These stay in the questionnaire as good practice. I am not claiming the section requires them: D1 to D5, S3, S4, T1, T2, L4, L5, X1, X2.

## What changed from the summaries
- The summaries said the rules reach AI inside third-party platforms a servicer does not control. The section itself says nothing about vendors. The FAQ puts the vendor angle in the third-party risk management program.
- The summaries called indemnification an obligation, which fits, but it is the servicer's duty to Freddie Mac, not something to ask a vendor.
- Audits against NIST 800-53 and ISO 27001, monitoring for performance, security breaches and biases, and the CIO, CTO, CISO or CRO approval line are in the section and were not in the summaries I had.
- Bulletin issue date (Dec 3, 2025) and effective date from the summaries: the Guide shows effective 03/03/2026 for the section and the bulletin's contents list agrees. The issue date is not checked.

## Next steps
Read Bulletin 2025-16 in full and the rest of the FAQs. Ask counsel about indemnification and the scope FAQ. Add questions only for rows still marked gap that a vendor can answer.
