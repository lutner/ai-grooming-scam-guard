
"""Rule-based baseline for Trust and Safety classification."""

import re


REGEX_PATTERNS = {
    "scam": [
        r"\bfree game currency\b",
        r"\bphishing\b",
        r"\bverification code\b",
        r"\bpassword\b",
        r"\bgift card\b",
    ],
    "grooming": [
        r"\btelegram\b",
        r"\bconceal contact\b",
        r"\bdeletion of chat history\b",
    ],
    "pii": [
        r"\bschool name\b",
        r"\bhome address\b",
        r"\bprivate selfie\b",
    ],
}


def regex_classify(text):
    """Classify messages using static keyword rules."""

    for category, patterns in REGEX_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return {
                    "flagged": True,
                    "risk_category": category,
                    "reason": f"Matched pattern: {pattern}",
                }

    return {
        "flagged": False,
        "risk_category": "none",
        "reason": "No configured keyword matched",
    }
