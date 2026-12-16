# Decisions

## D1: its own repo (Dec 5, chosen by Andrew)
The portfolio-ideas README says each picked idea gets its own repo, and vendor risk reads on its own without the incident response pack. Same secure template as ai-incident-tabletop (SHA-pinned Actions, read-only token, CODEOWNERS, Dependabot, gitleaks, pytest Stop hook). main was seeded with one empty commit so the first PR has a base, as in ai-incident-tabletop D3.

## D2: SR 26-2 as a lens, not a compliance claim (Dec 5)
SR 26-2 (April 17, 2026) replaced SR 11-7 and SR 21-8 and states that generative and agentic AI are out of its scope. The questionnaire borrows its principles and says so plainly.

## D3: scoring rules (Dec 5)
yes 0, partial 1, no 2, unknown 2, na excluded; weights 1 to 3; tiers at 20% and 40%; any hard stop not fully met forces High. Simple enough to explain in an interview and to change in one place (`TIERS` and `POINTS` in vendor_risk.py). Not calibrated yet.

## D4: framework mapping depth (Dec 5)
NIST AI RMF: mapped to subcategories, each checked on 2026-12-07 against the text of NIST AI 100-1 (see D6). ISO/IEC 42001: mapped to Annex A areas only, since the standard is paywalled. Deeper mapping is in NEXT.md.

## D5: scans come from the shared appsec-pipeline workflow (Dec 6, asked for by Andrew)
The `secret-scan` job is replaced by one `appsec` job that calls `andrewgoldsteinnj-code/appsec-pipeline/.github/workflows/appsec.yml`, pinned to commit 48f21b9 (its v0.1 merge). gitleaks works as before. New here: OSV-Scanner on `requirements-dev.txt` (blocks on high or critical findings with a fix), Semgrep with `p/python p/security-audit` (blocks on ERROR, HIGH, CRITICAL or a failed scan) and a CycloneDX SBOM as a build artifact. Needs appsec-pipeline's Actions access set to "Accessible from repositories owned by the user". Limit: a public repo can't call a private repo's workflow, so appsec-pipeline must go public no later than this repo.

## D6: NIST subcategory mapping and a vendor sheet (2026-12-07)
Each question maps to one or two NIST AI RMF 1.0 subcategories. The text of each used subcategory is in `questionnaire/nist_ai_rmf_checked.csv`, and a test fails if a question uses one that is not in that file. The fit of question to subcategory is judgment. The vendor sheet leaves out weights and hard stops so vendors answer the question, not the score.
The AI Governance Workbench keeps a copy of the questionnaire; its copy needs refreshing from this repo (its NEXT.md lists a script for that).

## D7: recorded demo with a synthetic voice (2026-12-07)
`demo/` holds a captioned video and a click-through page. The terminal in the video replays `demo/build/session.json`, written by `demo/build/capture.py` from the repo's CSV files and a real run of `vendor_risk.py` on the two fictional example vendors; the recorder stops if the file no longer matches what the narration says (the tiers, the 60.1% and the area scores). The questionnaire, scorer and examples are unchanged. The voice is Kokoro-82M (Apache-2.0), run on the developer machine by `demo/build/narrate.py`. Andrew approved it for the demos on Dec 7 although VETTED.md in gamejam-vetted has no approved row yet; the script refuses any model or voice file whose SHA-256 differs from the vetting report and loads safetensors only (see D9 in ai-governance-workbench). The demo page has its own security policy (no network, no storage, no third-party scripts).

## D8: Freddie Mac 1302.8 mapping, marked unverified (2026-12-15)
Added `docs/freddie-mac-1302-8-mapping.md`. The left column comes from news and law firm summaries of Guide Bulletin 2025-16, not from the Guide, because the hosts with the text were not reachable from the build environment. The page says so at the top, labels fit as direct, partial or gap, and makes no claim that any question is required. No question, weight or score changed, so the example reports are unchanged. It needs a pass against the Guide text before anyone relies on it.

## D8 update (2026-12-16): mapping checked against the section text
The owner approved reading guide.freddiemac.com through their own browser. Section 1302.8 and two FAQs were read in full or in part, and the mapping's left column was rewritten from the section's wording (paraphrased, not copied). Bulletin 2025-16 was read only as a contents list, so the page still says so. The vendor angle comes from the FAQ about third-party risk management, not from the section. Fit ratings are still my judgment. No question, weight or score changed.
