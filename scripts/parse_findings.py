"""
scripts/parse_findings.py
--------------------------
Parses Gitleaks' JSON report output into a clean list of finding dicts
that the rest of the bot can work with, independent of Gitleaks' exact
output schema quirks (which can vary slightly between versions).
"""

import json
import os

from mask_secret import mask_secret


def load_findings(report_path: str) -> list[dict]:
    """
    Load and normalize Gitleaks findings from its JSON report file.

    Handles the common cases gracefully:
    - File doesn't exist (no findings were written, e.g. Gitleaks found nothing)
    - File exists but is empty
    - File exists with valid findings

    Args:
        report_path: Path to the gitleaks JSON report file.

    Returns:
        List of normalized finding dicts:
        {file, line, rule_id, secret_masked, commit}
    """
    if not os.path.exists(report_path):
        return []

    with open(report_path, "r", encoding="utf-8") as f:
        raw_content = f.read().strip()

    if not raw_content:
        return []

    try:
        raw_findings = json.loads(raw_content)
    except json.JSONDecodeError:
        # Gitleaks report was malformed/truncated — treat as no parseable
        # findings rather than crashing the whole workflow.
        return []

    if not isinstance(raw_findings, list):
        return []

    findings = []
    for item in raw_findings:
        findings.append(
            {
                "file": item.get("File", "unknown"),
                "line": item.get("StartLine", "?"),
                "rule_id": item.get("RuleID", "unknown-rule"),
                "secret_masked": mask_secret(item.get("Secret", "")),
                "commit": (item.get("Commit", "") or "")[:8],
            }
        )

    return findings
