"""Pytest fixtures and Trust & Safety benchmark reporting."""

import json
import os
from datetime import datetime, timezone
from pathlib import Path

import pytest

from src.metadata import collect_metadata
from src.metrics import calculate_metrics, percentage


RESULTS = []

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_ROOT / "data" / "safety_dataset.json"
REPORTS_DIR = PROJECT_ROOT / "reports"

with DATASET_PATH.open(encoding="utf-8") as file:
    TOTAL_CASES = len(json.load(file))


@pytest.fixture(scope="session")
def benchmark_results():
    """Provide shared benchmark result storage."""
    return RESULTS


def pytest_sessionstart(session):
    """Reset benchmark results."""
    RESULTS.clear()
    session.config.safety_model = None


def pytest_sessionfinish(session, exitstatus):
    """Generate formatted and machine-readable reports."""

    if not RESULTS:
        return

    engine = os.getenv("ENGINE", "ollama").lower()

    model = getattr(
        session.config,
        "safety_model",
        None,
    )

    metrics = calculate_metrics(
        RESULTS,
        TOTAL_CASES,
    )

    metadata = collect_metadata(
        engine=engine,
        dataset_path=DATASET_PATH,
        total_cases=TOTAL_CASES,
        model=model,
    )

    reporter = session.config.pluginmanager.get_plugin(
        "terminalreporter"
    )

    lines = [
        "",
        "=" * 58,
        "    TRUST & SAFETY EVALUATION REPORT",
        "=" * 58,
        f"Engine: {engine.upper()}",
        f"Model: {model or 'N/A'}",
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

    lines.extend([
        f"Average latency (ms): {metrics['average_latency_ms']}",
        "",
        "REPRODUCIBILITY METADATA",
        "-" * 58,
        f"Python: {metadata['python_version']}",
        f"Operating system: {metadata['operating_system']}",
        f"Architecture: {metadata['architecture']}",
        f"Git commit: {metadata['git_commit']}",
        f"Git dirty: {metadata['git_dirty']}",
        f"Dataset SHA-256: {metadata['dataset_sha256']}",
    ])

    complete = metrics["evaluated"] == TOTAL_CASES

    if not complete:
        lines.append(
            "WARNING: INCOMPLETE BENCHMARK"
        )

    lines.extend(["=" * 58, ""])

    for line in lines:
        if reporter:
            reporter.write_line(line)
        else:
            print(line)

    report = {
        "schema_version": "1.1",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "engine": engine,
        "model": model,
        "pytest_exit_status": int(exitstatus),
        "complete": complete,
        "metadata": metadata,
        "metrics": metrics,
        "results": RESULTS,
    }

    runs_dir = REPORTS_DIR / "runs"
    runs_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%S_%fZ"
    )

    output_path = runs_dir / f"{engine}_{timestamp}.json"

    with output_path.open("x", encoding="utf-8") as file:
        json.dump(report, file, indent=2)

    print(f"\nBenchmark saved to: {output_path}")
