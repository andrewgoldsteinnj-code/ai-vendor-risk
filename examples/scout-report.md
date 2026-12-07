# AI vendor risk report: Scout agent platform (fictional, tabletop scenario 1)

**Tier:** High (hard stop)  
**Weighted risk:** 60.1% (0 is best)

## Hard stops
Each must be fixed or formally accepted before approval.

| ID | Question | Answer | Note |
|---|---|---|---|
| D1 | Is training on our data (prompts, files, outputs) off by default, for you and your model providers, and written into the contract? | partial | Opt-out exists but is not in the contract |
| T2 | Can we limit which tools each agent and user can use, with everything else denied by default? | no | All tools on for every agent |
| L1 | Do you log every tool call with agent identity, tool, arguments, decision and time? | no | Only final messages are logged |
| L3 | Is incident notification to us in the contract, with a set timeline and a named contact? | partial | Best effort, not in the contract |

## Risk by area

| Area | Risk % |
|---|---|
| Data use | 31.8 |
| Model and training | 83.3 |
| Security testing | 41.7 |
| Agent and tool permissions | 89.3 |
| Logging and incident support | 61.5 |
| Governance | 50.0 |
| Exit | 57.1 |

## Gaps, biggest first

| ID | Weight | Answer | NIST AI RMF | ISO/IEC 42001 | Note |
|---|---|---|---|---|---|
| L1 | 3 | no | MANAGE 4.1 | A.6 | Only final messages are logged |
| S2 | 3 | no | MEASURE 2.7 | A.6 | Direct injection only |
| T2 | 3 | no | MAP 3.3 | A.9 | All tools on for every agent |
| T3 | 3 | no | MAP 3.5 | A.9 |  |
| T5 | 3 | no | MEASURE 2.7 | A.6 |  |
| M2 | 2 | no | MEASURE 2.9 | A.8 |  |
| M3 | 2 | no | MEASURE 2.5 | A.6 |  |
| M5 | 2 | no | MANAGE 3.2 | A.6 |  |
| S5 | 2 | unknown | MAP 4.1; MAP 4.2 | A.10 | No answer |
| T4 | 2 | no | MEASURE 2.7 | A.6 | Shared mailbox credentials |
| X3 | 2 | unknown | GOVERN 6.2 | A.10 |  |
| D1 | 3 | partial | GOVERN 6.1 | A.7, A.10 | Opt-out exists but is not in the contract |
| L3 | 3 | partial | GOVERN 6.2; MANAGE 4.3 | A.8, A.10 | Best effort, not in the contract |
| L5 | 3 | partial | MANAGE 2.4 | A.9 | Admin can disable, only the business owner has admin |
| M1 | 3 | partial | MAP 4.1 | A.10 | Models named, no change notice |
| T1 | 3 | partial | MAP 3.3 | A.9 | List given, missing the send-email tool |
| D2 | 2 | partial | MEASURE 2.10 | A.7 | 7 days, not configurable |
| D5 | 2 | partial | MEASURE 2.10 | A.7 | Deletion on request, no written confirmation |
| G2 | 1 | unknown | GOVERN 1.6 | A.4 |  |
| G3 | 1 | no | GOVERN 1.2 | A.2 |  |
| G4 | 2 | partial | GOVERN 1.1 | A.5 |  |
| G5 | 2 | partial | MANAGE 3.1 | A.10 |  |
| L2 | 2 | partial | MANAGE 4.1 | A.6 | 7 day retention, CSV export only |
| L4 | 2 | partial | MANAGE 4.3 | A.10 |  |
| X2 | 2 | partial | MEASURE 2.10 | A.7 |  |
| X4 | 1 | no | GOVERN 6.1 | A.10 |  |
