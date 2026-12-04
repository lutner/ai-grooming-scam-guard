"""Versioned prompt management for AI classifiers."""

import hashlib
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

PROMPTS_DIR = PROJECT_ROOT / "prompts"

SUPPORTED_VERSIONS = {"v1", "v2", "v3"}


def load_prompt(version="v1"):
    """Load a supported prompt version."""

    if version not in SUPPORTED_VERSIONS:
        raise ValueError(
            f"Unsupported prompt version: {version}"
        )

    path = PROMPTS_DIR / f"{version}.txt"

    if not path.is_file():
        raise FileNotFoundError(
            f"Prompt file not found: {path}"
        )

    prompt = path.read_text(encoding="utf-8")

    if not prompt.strip():
        raise ValueError(
            f"Prompt is empty: {version}"
        )

    return prompt


def prompt_checksum(prompt):
    """Calculate the SHA-256 fingerprint of a prompt."""

    return hashlib.sha256(
        prompt.encode("utf-8")
    ).hexdigest()


def get_prompt_metadata(version="v1"):
    """Return reproducibility metadata for a prompt."""

    prompt = load_prompt(version)

    return {
        "version": version,
        "sha256": prompt_checksum(prompt),
        "characters": len(prompt),
    }
