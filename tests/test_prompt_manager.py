"""Unit tests for versioned prompt management."""

import hashlib

import pytest

from src.prompt_manager import (
    load_prompt,
    prompt_checksum,
    get_prompt_metadata,
)

from src.ollama_engine import SYSTEM_PROMPT


pytestmark = pytest.mark.unit


@pytest.mark.parametrize("version", ["v1", "v2", "v3"])
def test_load_supported_prompt(version):
    prompt = load_prompt(version)

    assert isinstance(prompt, str)
    assert prompt.strip()


def test_original_prompt_preserved():
    assert load_prompt("v1") == SYSTEM_PROMPT


def test_prompt_versions_are_different():
    assert load_prompt("v1") != load_prompt("v2")


@pytest.mark.parametrize(
    "version",
    ["v4", "", "../invalid"],
)
def test_unsupported_version(version):
    with pytest.raises(ValueError):
        load_prompt(version)


def test_prompt_checksum():
    prompt = "Synthetic prompt"

    expected = hashlib.sha256(
        prompt.encode("utf-8")
    ).hexdigest()

    assert prompt_checksum(prompt) == expected


def test_checksum_changes():
    assert prompt_checksum("Version one") != (
        prompt_checksum("Version two")
    )


def test_prompt_metadata():
    metadata = get_prompt_metadata("v1")

    assert metadata["version"] == "v1"
    assert len(metadata["sha256"]) == 64
    assert metadata["characters"] > 0


def test_missing_prompt_file(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "src.prompt_manager.PROMPTS_DIR",
        tmp_path,
    )

    with pytest.raises(FileNotFoundError):
        load_prompt("v1")


def test_empty_prompt_file(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "src.prompt_manager.PROMPTS_DIR",
        tmp_path,
    )

    path = tmp_path / "v1.txt"
    path.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="empty"):
        load_prompt("v1")
