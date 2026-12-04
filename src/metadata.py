"""Reproducibility metadata for safety evaluation reports."""

import hashlib
import platform
import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def git_command(*args):
    """Execute a read-only Git command."""

    try:
        result = subprocess.run(
            ["git", *args],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=True,
            timeout=5,
        )

        return result.stdout.strip()

    except (
        OSError,
        subprocess.SubprocessError,
    ):
        return None


def dataset_checksum(dataset_path):
    """Calculate the SHA-256 fingerprint of a dataset."""

    return hashlib.sha256(
        Path(dataset_path).read_bytes()
    ).hexdigest()


def collect_metadata(
    engine,
    dataset_path,
    total_cases,
    model=None,
):
    """Collect benchmark reproducibility information."""

    git_status = git_command("status", "--porcelain")

    return {
        "engine": engine,
        "model": model if engine == "ollama" else None,
        "python_version": platform.python_version(),
        "operating_system": platform.system(),
        "architecture": platform.machine(),
        "dataset_size": total_cases,
        "dataset_sha256": dataset_checksum(
            dataset_path
        ),
        "git_commit": git_command("rev-parse", "HEAD"),
        "git_dirty": (
            bool(git_status)
            if git_status is not None
            else None
        ),
        "inference_configuration": (
            {
                "temperature": 0.0,
                "think": False,
                "format": "json",
                "stream": False,
                "timeout_seconds": 180,
            }
            if engine == "ollama"
            else None
        ),
    }
