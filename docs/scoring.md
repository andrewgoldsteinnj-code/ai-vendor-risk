# How scoring works

## Points
| Answer | Points |
|---|---|
| yes | 0 |
| partial | 1 |
| no | 2 |
| unknown | 2 |
| na | left out |

Each question's points are multiplied by its weight (1 to 3). Weighted risk is the total divided by the most it could be, as a percentage. 0% means every applicable answer was yes.

## Tiers
| Weighted risk | Tier |
|---|---|
| under 20% | Low |
| 20% to under 40% | Medium |
| 40% and up | High |

## Hard stops
Five questions are hard stops: D1 (training on our data), S4 (tenant isolation), T2 (deny-by-default tools), L1 (tool call logs) and L3 (incident notice in the contract). Anything short of a full "yes" on a hard stop makes the tier High, whatever the percentage. A hard stop can still be accepted, but only as a written risk acceptance by the business owner, not by the score.

## Why unknown scores like no
A vendor that won't answer has not shown the control exists. Treating silence as a gap keeps the score from rewarding vague answers.
