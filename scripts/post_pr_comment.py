"""
scripts/post_pr_comment.py
----------------------------
Entry point run by the GitHub Action. Reads Gitleaks findings, formats a
Markdown PR comment, and posts it — editing SecretGuard's own previous
comment on re-push instead of spamming a new one each time.

Exits non-zero if secrets were found, so the Action step (and therefore
the required status check) fails and blocks merge when combined with a
branch protection rule on the consuming repo.
"""

import os
import sys

from github import Github
from parse_findings import load_findings

BOT_MARKER = "<!-- secretguard-bot -->"


def build_comment_body(findings: list[dict]) -> str:
    """Build the Markdown PR comment body for a given list of findings."""
    if not findings:
        return (
            "## ✅ SecretGuard — No secrets detected\n\n"
            "No potential secrets were found in this pull request.\n\n"
            f"{BOT_MARKER}"
        )

    header = f"## 🔐 SecretGuard found {len(findings)} potential secret(s) in this PR\n\n"
    table_header = "| File | Line | Rule | Masked Value |\n|---|---|---|---|\n"
    table_rows = ""
    for f in findings:
        table_rows += (
            f"| `{f['file']}` | {f['line']} | {f['rule_id']} | "
            f"`{f['secret_masked']}` |\n"
        )

    footer = (
        "\n**Action required:** Remove these secrets from the code, "
        "rotate any real credentials immediately, and if a finding is a "
        "verified false positive, add an allowlist entry in "
        "`.gitleaks.toml` rather than ignoring this comment.\n\n"
        f"{BOT_MARKER}"
    )

    return header + table_header + table_rows + footer


def find_existing_bot_comment(pr):
    """Return SecretGuard's previous comment on this PR, if any."""
    for comment in pr.get_issue_comments():
        if BOT_MARKER in comment.body:
            return comment
    return None


def main() -> int:
    token = os.environ["GITHUB_TOKEN"]
    repo_name = os.environ["REPO"]
    pr_number = int(os.environ["PR_NUMBER"])
    report_path = os.environ.get("REPORT_PATH", "gitleaks-report.json")

    findings = load_findings(report_path)
    comment_body = build_comment_body(findings)

    gh = Github(token)
    repo = gh.get_repo(repo_name)
    pr = repo.get_pull(pr_number)

    existing_comment = find_existing_bot_comment(pr)
    if existing_comment:
        existing_comment.edit(comment_body)
    else:
        pr.create_issue_comment(comment_body)

    if findings:
        print(f"SecretGuard: {len(findings)} finding(s) detected. Failing check.")
        return 1

    print("SecretGuard: no findings detected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
