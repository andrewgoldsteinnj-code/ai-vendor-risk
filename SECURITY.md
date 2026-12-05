# Security

This repo holds a questionnaire, a small standard-library scorer and tests. It doesn't connect to any service.

## Reporting a problem
Please don't open a public issue for a security problem. Once the repo is public, use GitHub's "Report a vulnerability" button on the Security tab.

## What CI blocks
- A secret in any commit (gitleaks, full history).
- A failed test (pytest).

## Adding a dependency
Ask Andrew first (CLAUDE.md). The scorer stays standard library only.
