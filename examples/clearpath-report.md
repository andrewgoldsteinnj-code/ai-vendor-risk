# AI vendor risk report: Clearpath Notes (fictional meeting summarizer)

**Tier:** Medium  
**Weighted risk:** 33.3% (0 is best)

## Risk by area

| Area | Risk % |
|---|---|
| Data use | 18.2 |
| Model and training | 72.2 |
| Security testing | 20.8 |
| Agent and tool permissions | 25.0 |
| Logging and incident support | 20.0 |
| Governance | 50.0 |
| Exit | 35.7 |

## Gaps, biggest first

| ID | Weight | Answer | NIST AI RMF | ISO/IEC 42001 | Note |
|---|---|---|---|---|---|
| G5 | 2 | no | MANAGE 3.1 | A.10 | Terms allow feature changes without notice |
| M3 | 2 | no | MEASURE 2.5 | A.6 | No accuracy testing shared |
| M5 | 2 | no | MANAGE 3.2 | A.6 | Model changes without notice |
| X3 | 2 | unknown | GOVERN 6.2 | A.10 | No answer |
| M1 | 3 | partial | MAP 4.1 | A.10 | Models named, change notice by blog post only |
| S2 | 3 | partial | MEASURE 2.7 | A.6 | Annual pen test, prompt injection only lightly covered |
| T5 | 3 | partial | MEASURE 2.7 | A.6 | Transcripts are untrusted, but no tested defenses documented |
| D2 | 2 | partial | MEASURE 2.10 | A.7 | 90 days, not configurable |
| D5 | 2 | partial | MEASURE 2.10 | A.7 | Deletes on request, confirmation by support ticket only |
| G4 | 2 | partial | GOVERN 1.1 | A.5 |  |
| L2 | 2 | partial | MANAGE 4.1 | A.6 | Audit log of who viewed notes, 90 days, no SIEM export |
| L4 | 2 | partial | MANAGE 4.3 | A.10 |  |
| M2 | 2 | partial | MEASURE 2.9 | A.8 | Short system card, no evaluation results |
| S5 | 2 | partial | MAP 4.1; MAP 4.2 | A.10 |  |
| G2 | 1 | partial | GOVERN 1.6 | A.4 |  |
| G3 | 1 | partial | GOVERN 1.2 | A.2 | Aligning to NIST AI RMF, no certification |
| X4 | 1 | partial | GOVERN 6.1 | A.10 | Evidence on request, no audit right |
