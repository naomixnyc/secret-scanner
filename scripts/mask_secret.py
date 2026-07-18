"""
scripts/mask_secret.py
-----------------------
Redacts secret values before they are ever displayed in a PR comment,
Actions log, or anywhere else. This module exists to make a deliberate
security decision visible and testable: the actual secret value must
never leave the CI runner in plaintext.
"""


def mask_secret(value: str) -> str:
    """
    Mask a secret string, revealing only the first 4 and last 4 characters.

    Examples:
        "AKIAFAKEEXAMPLE1234" -> "AKIA••••••••••••1234"
        "short"               -> "••••••••"  (too short to safely partial-reveal)

    Args:
        value: The raw, unmasked secret string.

    Returns:
        A masked string safe for display.
    """
    if not value:
        return "••••••••"

    if len(value) <= 8:
        return "•" * 8

    visible_prefix = value[:4]
    visible_suffix = value[-4:]
    hidden_len = len(value) - 8
    return f"{visible_prefix}{'•' * hidden_len}{visible_suffix}"
