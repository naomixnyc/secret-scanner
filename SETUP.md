# Setup Guide

## 1. Use this repo
Either fork this repo directly, or copy its contents into your own repository. No changes are required to run it as-is.

## 2. Enable branch protection (required to actually block merges)
SecretGuard fails its own Action step when a secret is found, but GitHub only *blocks the merge button* if you require that check to pass:

1. Go to your repo → **Settings** → **Branches**
2. Add a branch protection rule for `main`
3. Enable **Require status checks to pass before merging**
4. Select the `secret-scan` check (it will appear in the list after the workflow has run at least once)
5. Save

## 3. No secrets/API keys needed
SecretGuard only uses the `GITHUB_TOKEN` that GitHub Actions provides automatically to every workflow run — no setup required, no cost, no external account.

## 4. Local development (optional)
If you want to run the parsing/comment-formatting scripts locally to test changes:

```bash
python3 -m pip install -r requirements.txt
```

Note: `python3 -m pip` is used instead of plain `pip` for compatibility with environments where `pip` is not directly on PATH.

## 5. Handling false positives
If Gitleaks flags something that isn't a real secret (e.g., a placeholder or example value in documentation), add an allowlist entry to `.gitleaks.toml`:

```toml
[allowlist]
paths = [
  '''docs/example\.md''',
]
```

Only allowlist verified false positives — never use this to silence a real finding.

## 6. Testing it end-to-end
1. Open a PR that adds a line to `test_repo_samples/fake_secrets.py`, or paste a new fake secret elsewhere.
2. Watch the Action run — SecretGuard should comment on the PR and the check should fail.
3. Remove the secret and push again — the comment should update to a passing state and the check should go green.

## 7. Testing Notes

When testing detection manually, avoid using AWS's official documentation
example key (`AKIAIOSFODNN7EXAMPLE`) — Gitleaks' default ruleset explicitly
allowlists this specific value since it appears constantly in legitimate
docs/tutorials, so it will never trigger a finding.

Use a fake key that matches the real AWS format (`AKIA` + 16 characters)
but isn't a known example, e.g.:

```python
TEST_KEY = "AKIATESTFAKEKEYABCDE"
```
