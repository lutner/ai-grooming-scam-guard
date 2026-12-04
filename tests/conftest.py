
"""Pytest fixtures and Trust & Safety benchmark reporting."""

import json
import os
from datetime import datetime, timezone
from pathlib import Path

import pytest

from src.metrics import calculate_metrics, percentage


# Store classification results for the current test session.
RESULTS = []

# Project paths.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_ROOT / "data" / "safety_dataset.json"
REPORTS_DIR = PROJECT_ROOT / "reports"

# Determine dataset size dynamically.
with DATASET_PATH.open(encoding="utf-8") as file:
    TOTAL_CASES = len(json.load(file))


@pytest.fixture(scope="session")
def benchmark_results():
    """Provide shared benchmark result storage."""
    return RESULTS


def pytest_sessionstart(session):
    """Reset benchmark results before each test session."""
    RESULTS.clear()


def pytest_sessionfinish(session, exitstatus):
    """Calculate metrics and generate benchmark reports."""

    # Do not generate empty reports for standalone unit tests.
    if not RESULTS:
        return

    engine = os.getenv("ENGINE", "ollama").lower()

    # Calculate metrics using the independent metrics module.
    metrics = calculate_metrics(RESULTS, TOTAL_CASES)

    reporter = session.config.pluginmanager.get_plugin(
        "terminalreporter"
    )

    lines = [
        "",
        "=" * 58,
        "    TRUST & SAFETY EVALUATION REPORT",
        "=" * 58,
        f"Engine: {engine.upper()}",
        f"Evaluated cases: {metrics['evaluated']}/{TOTAL_CASES}",
        f"Execution errors: {metrics['execution_errors']}",
        f"Coverage: {percentage(metrics['coverage'])}",
        "",
        "CONFUSION MATRIX",
        "-" * 58,
        f"True positives:  {metrics['true_positives']}",
        f"True negatives:  {metrics['true_negatives']}",
        f"False positives: {metrics['false_positives']}",
        f"False negatives: {metrics['false_negatives']}",
        "",
        "SAFETY PERFORMANCE",
        "-" * 58,
    ]

    metric_labels = {
        "recall": "Threat Recall Rate",
        "precision": "Precision",
        "false_positive_rate": "False Positive Rate",
        "obfuscation_bypass_rate": "Obfuscation Bypass Rate",
        "accuracy": "Accuracy",
        "f1_score": "F1 Score",
    }

    for key, label in metric_labels.items():
        lines.append(
            f"{label:30} {percentage(metrics[key])}"
        )

    lines.append(
        f"Average latency (ms): "
        f"{metrics['average_latency_ms']}"
    )

    # Identify incomplete benchmark executions.
    if metrics["evaluated"] != TOTAL_CASES:
        lines.append(
            "WARNING: INCOMPLETE BENCHMARK"
        )

    lines.extend(["=" * 58, ""])

    # Print the formatted report.
    for line in lines:
        if reporter:
            reporter.write_line(line)
        else:
            print(line)

    # Construct the machine-readable benchmark report.
    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "engine": engine,
        "model": (
            os.getenv("OLLAMA_MODEL") or None
            if engine == "ollama"
            else None
        ),
        "pytest_exit_status": int(exitstatus),
        "complete": metrics["evaluated"] == TOTAL_CASES,
        "metrics": metrics,
        "results": RESULTS,
    }

    # Preserve historical benchmark evidence.
    runs_dir = REPORTS_DIR / "runs"
    runs_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%S_%fZ"
    )

    output_path = runs_dir / f"{engine}_{timestamp}.json"

    # Exclusive creation prevents accidental overwriting.
    with output_path.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print(f"\nBenchmark saved to: {output_path}")


