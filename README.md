# 🔐 SecretGuard — Automated Secret Detection for CI/CD

> Prevents leaked credentials from ever reaching your main branch — automatically, on every pull request.

![Build Status](https://img.shields.io/github/actions/workflow/status/YOUR_USERNAME/secretguard/scan.yml?branch=main)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.11-blue)

## Why This Matters

Leaked API keys and credentials are one of the most common real-world causes of breaches — Uber, Toyota, and Samsung have all had incidents traced back to secrets committed to source control. SecretGuard closes this gap **before code merges**, not after, in a post-mortem.

## What It Does

- Scans every pull request for secrets (AWS keys, private keys, database URLs, generic API tokens, and more) using [Gitleaks](https://github.com/gitleaks/gitleaks)
- Posts a PR comment summarizing findings — values are always masked, never exposed
- **Fails the CI check** to block merge when a secret is found
- Edits its own comment on re-push instead of spamming the PR with duplicates
- Runs entirely on GitHub Actions' free tier — no paid services, no external hosting

## Skills Demonstrated

- CI/CD security automation (GitHub Actions)
- GitHub REST API scripting (PR comments, check status) via PyGithub
- Secure secret handling — masking sensitive output, never logging raw values
- Python scripting & JSON parsing with defensive error handling
- DevSecOps "shift-left" security principles
- Policy extension (custom Gitleaks rule + allowlist configuration)

## How It Works

```
Pull Request opened/updated
        │
        ▼
Gitleaks scans the diff for secret patterns
        │
        ▼
Python bot parses findings, masks values
        │
        ▼
PR comment posted (or existing comment updated)
        │
        ▼
Check fails if any secret found → merge blocked
```

## Demo

Open a PR against `test_repo_samples/fake_secrets.py` (intentionally fake, non-functional credentials) to see SecretGuard flag them and block the check. Remove the fake secrets and push again to see the same comment update to a passing state.

## Setup

See [SETUP.md](SETUP.md) for how to enable this on your own repo, including the required branch protection rule.

## License

MIT
