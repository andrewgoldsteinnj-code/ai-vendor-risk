# Progress

## 2026-12-05: v0.1
- 34 questions in 7 areas with evidence, weights, hard stops and framework mapping.
- Standard-library scorer that writes a Markdown report.
- Worked example: Scout from ai-incident-tabletop scenario 1 scores High with four hard stops.
- Repo template, CI and tests.

## 2026-12-05: one-pager and Medium example
- docs/one-page.md: ten questions for business owners, covering all five hard stops, with links to the tabletop scenarios that show why.
- Clearpath Notes: a fictional meeting summarizer that scores Medium (33.3%) with no hard stops.

## 2026-12-06: shared AppSec pipeline (D5)
- CI's gitleaks job replaced by one call to appsec-pipeline at 48f21b9, which adds OSV-Scanner, Semgrep and an SBOM. A hygiene test checks the pinned call.
- Dry run of the pipeline on this branch with the real pinned tools (local stand-in for the runner): gitleaks no leaks, OSV no findings, Semgrep 0 findings. Not yet run on GitHub: Actions is blocked by an account billing message.

## 2026-12-07: local check
- Added `scripts/check.sh` (copied from appsec-pipeline PR #3) and `.appsec-check.env`: tests, gitleaks, OSV-Scanner and Semgrep run on the developer machine with the same pins and gates as CI. CI is unchanged. Ran it here: all stages PASS (Semgrep through a sandbox-only docker wrapper for the egress proxy CA, not in the repo).

## 2026-12-07: NIST subcategories and vendor sheet (D6)
- NIST AI RMF mapping moved from category to subcategory level. 21 subcategories read in NIST AI 100-1 and quoted in `questionnaire/nist_ai_rmf_checked.csv`; a test ties the questions to that file.
- `scripts/export_vendor_sheet.py` writes `examples/vendor-sheet.csv`. A test checks it matches the generator, hides the scoring and scores the same as the answers file when filled in.
- Example reports regenerated for the new NIST column.

## 2026-12-07: recorded demo (D7)
- Added `demo/`: a video of about 2 minutes (synthetic voice, closed captions, a second copy with captions burned in) and a click-through page. It shows three hard-stop questions, Scout's answers, Scout's report (High, 60.1%), risk by area, and ClearPath rating Medium with no hard stops. 32 tests passed during the recording run. The questionnaire and scorer did not change.

## 2026-12-07: ready to publish
- README tidied for a public audience (shorter checks section, stale deploy notes removed). Full history scanned with gitleaks before making the repo public: no leaks.

## 2026-12-15: Freddie Mac mapping (D8)
- Added `docs/freddie-mac-1302-8-mapping.md`, unverified, from secondary summaries. Questions, scorer and examples unchanged.

## 2026-12-16: Freddie Mac mapping checked against Section 1302.8
- Rewrote `docs/freddie-mac-1302-8-mapping.md` from the section text and two FAQs; bulletin only partly read. Test updated. Questions, scorer and examples unchanged.

## 2026-12-29: wording in D3
- `DECISIONS.md` D3 said the scoring rules are simple enough to explain "in an interview". It now says "to explain and to change in one place". No question, weight, score, example or test changed. The Freddie Mac mapping is a citation of a public rule and stays as it is.
