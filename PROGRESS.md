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
