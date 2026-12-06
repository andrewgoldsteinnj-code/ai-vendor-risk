# Security

This repo holds a questionnaire, a small standard-library scorer and tests. It doesn't connect to any service.

## Reporting a problem
Please don't open a public issue for a security problem. Once the repo is public, use GitHub's "Report a vulnerability" button on the Security tab.

## What CI blocks
The scans run from the shared [appsec-pipeline](https://github.com/andrewgoldsteinnj-code/appsec-pipeline) workflow, pinned to a commit (DECISIONS D5).
- A secret in any commit (gitleaks, full history).
- A high or critical finding with a fixed release in `requirements-dev.txt` (OSV-Scanner).
- A Semgrep finding rated ERROR, HIGH or CRITICAL, or a Semgrep scan that fails.
- A failed test (pytest).

## Adding a dependency
Ask Andrew first (CLAUDE.md). The scorer stays standard library only.
