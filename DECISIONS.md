# Decisions

## D1: its own repo (Dec 5, chosen by Andrew)
The portfolio-ideas README says each picked idea gets its own repo, and vendor risk reads on its own without the incident response pack. Same secure template as ai-incident-tabletop (SHA-pinned Actions, read-only token, CODEOWNERS, Dependabot, gitleaks, pytest Stop hook). main was seeded with one empty commit so the first PR has a base, as in ai-incident-tabletop D3.

## D2: SR 26-2 as a lens, not a compliance claim (Dec 5)
SR 26-2 (April 17, 2026) replaced SR 11-7 and SR 21-8 and states that generative and agentic AI are out of its scope. The questionnaire borrows its principles and says so plainly.

## D3: scoring rules (Dec 5)
yes 0, partial 1, no 2, unknown 2, na excluded; weights 1 to 3; tiers at 20% and 40%; any hard stop not fully met forces High. Simple enough to explain in an interview and to change in one place (`TIERS` and `POINTS` in vendor_risk.py). Not calibrated yet.

## D4: framework mapping depth (Dec 5)
NIST AI RMF: GOVERN 6.1 and 6.2 checked against their text; the rest mapped at category level. ISO/IEC 42001: mapped to Annex A areas only, since the standard is paywalled. Deeper mapping is in NEXT.md.

## D5: scans come from the shared appsec-pipeline workflow (Dec 6, asked for by Andrew)
The `secret-scan` job is replaced by one `appsec` job that calls `andrewgoldsteinnj-code/appsec-pipeline/.github/workflows/appsec.yml`, pinned to commit 48f21b9 (its v0.1 merge). gitleaks works as before. New here: OSV-Scanner on `requirements-dev.txt` (blocks on high or critical findings with a fix), Semgrep with `p/python p/security-audit` (blocks on ERROR, HIGH, CRITICAL or a failed scan) and a CycloneDX SBOM as a build artifact. Needs appsec-pipeline's Actions access set to "Accessible from repositories owned by the user". Limit: a public repo can't call a private repo's workflow, so appsec-pipeline must go public no later than this repo.
