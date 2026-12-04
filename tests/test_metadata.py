"""Unit tests for benchmark reproducibility metadata."""

import hashlib
import subprocess

from unittest.mock import patch

import pytest

from src.metadata import (
    collect_metadata,
    dataset_checksum,
    git_command,
)


pytestmark = pytest.mark.unit


def test_dataset_checksum(tmp_path):
    dataset = tmp_path / "dataset.json"
    dataset.write_bytes(b"[]")

    expected = hashlib.sha256(b"[]").hexdigest()

    assert dataset_checksum(dataset) == expected


def test_dataset_checksum_changes(tmp_path):
    dataset = tmp_path / "dataset.json"

    dataset.write_bytes(b"[]")
    original = dataset_checksum(dataset)

    dataset.write_bytes(b"[1]")
    modified = dataset_checksum(dataset)

    assert original != modified


@patch("src.metadata.subprocess.run")
def test_git_command_success(mock_run):
    mock_run.return_value.stdout = "abc123\n"

    assert git_command("rev-parse", "HEAD") == "abc123"


@patch("src.metadata.subprocess.run")
def test_git_command_failure(mock_run):
    mock_run.side_effect = subprocess.CalledProcessError(
        1,
        ["git"],
    )

    assert git_command("rev-parse", "HEAD") is None


@patch("src.metadata.subprocess.run")
def test_git_command_unavailable(mock_run):
    mock_run.side_effect = FileNotFoundError()

    assert git_command("status") is None


@patch("src.metadata.git_command")
def test_regex_metadata(mock_git, tmp_path):
    dataset = tmp_path / "dataset.json"
    dataset.write_text("[]", encoding="utf-8")

    mock_git.side_effect = ["", "abc123"]

    metadata = collect_metadata(
        engine="regex",
        dataset_path=dataset,
        total_cases=15,
    )

    assert metadata["engine"] == "regex"
    assert metadata["model"] is None
    assert metadata["dataset_size"] == 15
    assert metadata["git_commit"] == "abc123"
    assert metadata["git_dirty"] is False
    assert metadata["inference_configuration"] is None


@patch("src.metadata.git_command")
def test_ollama_metadata(mock_git, tmp_path):
    dataset = tmp_path / "dataset.json"
    dataset.write_text("[]", encoding="utf-8")

    mock_git.side_effect = [" M README.md", "abc123"]

    metadata = collect_metadata(
        engine="ollama",
        dataset_path=dataset,
        total_cases=15,
        model="qwen3:4b",
    )

    assert metadata["model"] == "qwen3:4b"
    assert metadata["git_dirty"] is True

    config = metadata["inference_configuration"]

    assert config["temperature"] == 0.0
    assert config["think"] is False
    assert config["format"] == "json"
    assert config["stream"] is False
    assert config["timeout_seconds"] == 180


@patch("src.metadata.git_command")
def test_missing_git_metadata(mock_git, tmp_path):
    dataset = tmp_path / "dataset.json"
    dataset.write_text("[]", encoding="utf-8")

    mock_git.return_value = None

    metadata = collect_metadata(
        engine="regex",
        dataset_path=dataset,
        total_cases=15,
    )

    assert metadata["git_commit"] is None
    assert metadata["git_dirty"] is None
