# AI Vendor Risk Questionnaire (v0.1)

A questionnaire and scorer for deciding whether to approve an AI vendor, especially one whose product runs agents that can take actions. Every question is phrased so "yes" is the lower-risk answer, and each one maps to NIST AI RMF and ISO/IEC 42001.

Built with Claude Code, reviewed by Andrew Goldstein.

## Why this exists
Most vendor security questionnaires were written for SaaS that stores data. AI vendors add new questions: is our data used for training, which models sit underneath, can the AI act on its own, and will we have logs when it does something wrong. The incident in [ai-incident-tabletop](https://github.com/andrewgoldsteinnj-code/ai-incident-tabletop) scenario 1 ends with a vendor who kept 7 days of logs and never recorded tool calls. This is the questionnaire that would have caught that before purchase.

## What's in the repo
| Path | What it is |
|---|---|
| [questionnaire/questions.csv](questionnaire/questions.csv) | 34 questions in 7 areas, with evidence to request, weight (1 to 3), hard stop flag and framework mapping |
| [examples/vendor-sheet.csv](examples/vendor-sheet.csv) | Vendor-facing answer sheet made by `scripts/export_vendor_sheet.py`: question and evidence to attach, no weights, hard stops or framework IDs. The filled sheet works as the scorer's answers file. |
| [vendor_risk.py](vendor_risk.py) | Scorer. Standard library only. Writes a Markdown report. |
| [examples/scout-answers.csv](examples/scout-answers.csv) | Answers for "Scout", the fictional agent platform from the tabletop |
| [examples/scout-report.md](examples/scout-report.md) | The report the scorer produced for Scout |
| [examples/clearpath-answers.csv](examples/clearpath-answers.csv) and [report](examples/clearpath-report.md) | A fictional meeting summarizer with no agent actions. Scores Medium with no hard stops, to show the range. |
| [docs/one-page.md](docs/one-page.md) | The ten questions a business owner should ask a vendor before requesting an AI tool |
| [docs/scoring.md](docs/scoring.md) | How the score, tiers and hard stops work |

## Run it
```
python vendor_risk.py questionnaire/questions.csv examples/scout-answers.csv --vendor "Scout"
```
Answers are `yes`, `partial`, `no`, `unknown` or `na`. A missing answer counts as `unknown`, which scores like `no`.

## Recorded demo
A video with a synthetic voice and closed captions, plus a click-through of the same steps, as plain static files made from a real local run: [demo/README.md](demo/README.md).

## Frameworks
- **NIST AI RMF 1.0.** Every question maps to one or two subcategories. On 2026-12-07 each of the 21 subcategories used was read in the text of NIST AI 100-1 (January 2023) and is quoted in [questionnaire/nist_ai_rmf_checked.csv](questionnaire/nist_ai_rmf_checked.csv). That the subcategory exists and says what the file says is checked; which one best fits a question is judgment.
- **ISO/IEC 42001:2023 Annex A.** Mapped to control areas (A.2 to A.10), not single controls, because the standard is paywalled and control numbers weren't checked against it.
- **Federal Reserve SR 26-2 (April 17, 2026).** It replaced SR 11-7 and says generative and agentic AI are not in its scope. So this questionnaire does not claim SR 26-2 compliance. It borrows SR 26-2's model risk principles (effective challenge, conceptual soundness, outcomes analysis, ongoing monitoring) as a lens, and the `sr_26_2_principle` column says which one each question tests.

## Check locally before you push

GitHub Actions can be unavailable, so run the checks on your own machine first. `scripts/check.sh` runs the tests, a gitleaks history scan, OSV-Scanner and Semgrep with the same pins and blocking rules as the shared pipeline ([appsec-pipeline](https://github.com/andrewgoldsteinnj-code/appsec-pipeline)), and prints a PASS or FAIL line per stage. Paste that summary into the PR description.

```
pip install -r requirements-dev.txt
scripts/check.sh                 # all stages
scripts/check.sh --install-hook  # run it on every git push (skip once with git push --no-verify)
```

It needs bash, git, curl, python3 and Docker (Semgrep runs in its pinned image). A missing Docker is a FAIL, and `--skip sast` is shown as SKIPPED. Settings are in `.appsec-check.env`. The CI workflow is unchanged. The script is a copy from appsec-pipeline and can fall behind its pins.

## Known limits
- Weights, tier cut points and hard stops are one practitioner's judgment and have not been calibrated against real vendor reviews.
- A vendor's "yes" is a claim. The evidence column says what to ask for; this tool does not check evidence.
- Not legal advice. Contract and AI-law questions need counsel.
- Framework mappings were checked on 2026-12-05 to the level stated above.
