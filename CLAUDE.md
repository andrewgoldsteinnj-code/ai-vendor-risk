# AI Vendor Risk Questionnaire: rules for Claude Code

Read DECISIONS.md before starting work. Log finished work in PROGRESS.md.

## Rules
- Build fresh. No questionnaires, vendor answers or client details from any company or college. Example vendors are fictional.
- No secrets ever. Never commit keys, tokens or .env files.
- Plain writing: no em dashes, no filler. Every question is phrased so "yes" is the lower-risk answer.
- Framework IDs are checked against the source before they go in. If only checked at category or area level, say so.
- Standard library only for the scorer. Ask Andrew before adding any dependency or anything that costs money.
- The README says it was built with Claude Code and reviewed by Andrew Goldstein, and lists known limits.
- Small and done beats big. New ideas go in NEXT.md.

## Workflow
- Work on a feature branch and open a draft PR. Never push to main.
- Tests must pass before finishing (a Stop hook runs `pytest -q`).
- After changing questions or the scorer, regenerate the example reports in `examples/`; a test checks they match.
- Dev tools: `pip install -r requirements-dev.txt`.
- Before every push or PR, run `scripts/check.sh` (tests, secret scan, dependency scan, Semgrep, the same checks CI runs) and paste its summary block into the PR description. GitHub Actions may be unavailable, so don't rely on it. `scripts/check.sh --install-hook` runs it on every push.
