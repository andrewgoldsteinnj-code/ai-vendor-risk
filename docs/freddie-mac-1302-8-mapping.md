# Mapping to Freddie Mac Guide Section 1302.8 and Bulletin 2025-16

**Status: not verified against the Guide.** I could not open the text of Section 1302.8 or Bulletin 2025-16 when I wrote this (the sites that host it were blocked in my build environment). The left column below is built from news and law firm summaries seen through a web search on Dec 15, 2026, not from the Guide. Treat every row as a lead to check, and before relying on any of it, read the current Freddie Mac Single-Family Seller/Servicer Guide and the bulletin itself.

Summary sources (secondary, not the Guide): [National Mortgage Professional](https://nationalmortgageprofessional.com/news/algorithmic-servicer/), [Best Law Firms](https://www.bestlawfirms.com/articles/fannie-mae-and-freddie-mac-set-new-ai/7874), [JD Supra](https://www.jdsupra.com/legalnews/fannie-mae-and-freddie-mac-set-new-ai-5964926/). One summary attributes the bulletin to the wrong agency, which is a reason to go to the source.

What the summaries say, in short: Guide Bulletin 2025-16 (issued Dec 3, 2025, effective March 3, 2026 per the summaries) amends Sections 1302.2 and 1302.8 for sellers and servicers that use AI or machine learning in origination or servicing. They say it covers AI inside third-party platforms the seller or servicer does not control, and calls for enterprise-wide AI risk policies, assigned roles, monitoring, audits, attention to threats such as data poisoning and adversarial inputs, and an indemnification obligation.

## Who this questionnaire is for
Section 1302.8, as summarized, puts duties on the seller or servicer. This questionnaire is what a seller or servicer could send to an AI vendor. So it can help gather evidence about the vendor side of those duties. It does not cover the seller or servicer's own policy, roles, monitoring or audit program.

## Mapping
"Fit" is my judgment: **direct** (the question asks for the evidence), **partial** (it touches it), **gap** (nothing asks).

| Point in the summaries (unverified) | Questions | Fit | Note |
|---|---|---|---|
| AI used by a third-party vendor the servicer does not control | all 34 | direct | This is the questionnaire's whole purpose. M1, S5, G5 and X3 are closest: which models sit underneath, review of third-party models and plugins, notice of changes, fallback if a provider changes. |
| Enterprise-wide AI risk policy and assigned roles | G1, G2, G4 | partial | These ask about the vendor's policy, owner and inventory. The servicer's own policy is out of scope. |
| Ongoing monitoring | L1, L2, M5, G5, X4 | partial | Covers logs, model version notice and the right to ask for evidence. Nothing asks how the vendor watches output quality or drift over time. |
| Audits | S1, X4 | partial | Independent assessments and a yearly evidence or audit request. Nothing covers an audit of the AI model's behavior. |
| Threats such as data poisoning and adversarial inputs | S2, S5, T5 | partial | Prompt injection tests, review of third-party datasets, and defenses against hidden instructions. Nothing asks about training data poisoning directly. |
| Fairness of AI that affects decisions about people | M4, M3 | partial | Whether the summaries or the Guide require this is not confirmed. Listed because servicing letters and loss mitigation affect people. |
| Which AI laws or rules apply to the use | G4 | partial | Asks the vendor to map laws and how our use would be classified. It does not name any mortgage rule. |
| Indemnification obligation | none | gap | A contract term, not a question the vendor answers yes or no. Needs counsel. This is not legal advice. |

## Questions with no point from the summaries
These stay in the questionnaire as good practice. I am not claiming the Guide requires them: D1 to D5, S3, S4, T1 to T4, L3 to L5, X1, X2, G3.

## Next steps
Read the Guide text and the bulletin, replace the left column with the actual requirement wording and section numbers, and rerun the fit check. Add questions only for rows still marked gap that a vendor can answer. Ask counsel about indemnification.
