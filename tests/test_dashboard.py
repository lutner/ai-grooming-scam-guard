"""Automated UI tests for the Streamlit dashboard."""

import json
from pathlib import Path

import pytest

from streamlit.testing.v1 import AppTest


pytestmark = pytest.mark.unit


PROJECT_ROOT = Path(__file__).resolve().parents[1]


THRESHOLDS = {
    "coverage": 1.0,
    "recall": 0.95,
    "precision": 0.95,
    "false_positive_rate": 0.05,
    "f1_score": 0.95,
    "execution_errors": 0,
}

del THRESHOLDS["precision"]


FAILING_METRICS = {
    "coverage": 1.0,
    "recall": 26 / 30,
    "precision": 1.0,
    "accuracy": 0.92,
    "f1_score": 52 / 56,
    "false_positive_rate": 0.0,
    "execution_errors": 0,
}


PASSING_METRICS = {
    **FAILING_METRICS,
    "recall": 1.0,
    "accuracy": 1.0,
    "f1_score": 1.0,
}


@pytest.fixture
def workspace(tmp_path, monkeypatch):

    app_path = PROJECT_ROOT / "dashboard.py"

    reports = tmp_path / "reports" / "runs"
    reports.mkdir(parents=True)

    config = tmp_path / "config"
    config.mkdir()

    config_path = config / "safety_thresholds.json"

    config_path.write_text(
        json.dumps({
            "thresholds": THRESHOLDS,
        }),
        encoding="utf-8",
    )

    monkeypatch.setenv(
        "SAFETY_REPORTS_DIR",
        str(reports),
    )

    monkeypatch.setenv(
        "SAFETY_CONFIG_PATH",
        str(config_path),
    )

    return app_path, reports


def write_report(path, data):
    path.write_text(
        json.dumps(data),
        encoding="utf-8",
    )


def create_prompt_report(
    reports,
    metrics=None,
    complete=True,
):
    if metrics is None:
        metrics = FAILING_METRICS

    report = {
        "complete": complete,
        "model": "qwen3:4b",
        "timestamp": "2026-12-04T10:00:00Z",
        "metadata": {
            "dataset_name": "synthetic_test.json",
        },
        "metrics": {
            "v1": metrics,
        },
        "results": {
            "v1": [],
        },
    }

    write_report(
        reports / "prompts_test.json",
        report,
    )


def create_hybrid_report(reports):

    metrics = {
        "threat_interception_rate": 0.90,
        "review_rate": 0.30,
        "benign_flag_rate": 0.0,
    }

    report = {
        "complete": True,
        "execution_successful": True,
        "model": "qwen3:4b",
        "metadata": {
            "dataset_name": "synthetic_test.json",
        },
        "metrics": {
            "or": metrics,
            "and": metrics,
            "consensus": metrics,
        },
    }

    write_report(
        reports / "hybrid_test.json",
        report,
    )


def start_app(workspace):

    app_path, _ = workspace

    app = AppTest.from_file(
        str(app_path),
        default_timeout=30,
    )

    app.run()

    assert not app.exception

    return app


def navigate(app, page):

    app.sidebar.radio[0].set_value(page).run()

    assert not app.exception

    return app


def test_application_startup(workspace):

    app = start_app(workspace)

    assert app.title[0].value == (
        "AI Grooming & Scam Guard"
    )


def test_sidebar_navigation(workspace):

    app = start_app(workspace)

    assert list(app.sidebar.radio[0].options) == [
        "Overview",
        "Hybrid Benchmarks",
        "Prompt Comparison",
        "Safety Quality Gates",
    ]


def test_overview_metrics(workspace):

    _, reports = workspace

    create_prompt_report(reports)
    create_hybrid_report(reports)

    app = start_app(workspace)

    metrics = {
        item.label: str(item.value)
        for item in app.metric
    }

    assert metrics["Prompt Reports"] == "1"
    assert metrics["Hybrid Reports"] == "1"
    assert metrics["Total Reports"] == "2"


def test_hybrid_benchmark_page(workspace):

    _, reports = workspace

    create_hybrid_report(reports)

    app = start_app(workspace)

    navigate(app, "Hybrid Benchmarks")

    assert app.header[0].value == (
        "Hybrid Benchmark Explorer"
    )

    assert len(app.dataframe) >= 1


def test_prompt_comparison_page(workspace):

    _, reports = workspace

    create_prompt_report(reports)

    app = start_app(workspace)

    navigate(app, "Prompt Comparison")

    assert app.header[0].value == (
        "Prompt Performance Comparison"
    )

    metrics = {
        item.label: str(item.value)
        for item in app.metric
    }

    assert metrics["V1 Recall"] == "86.67%"


def test_quality_gate_fail(workspace):

    _, reports = workspace

    create_prompt_report(
        reports,
        FAILING_METRICS,
    )

    app = start_app(workspace)

    navigate(app, "Safety Quality Gates")

    assert any(
        item.value == "Quality Gate: FAIL"
        for item in app.error
    )


def test_quality_gate_pass(workspace):

    _, reports = workspace

    create_prompt_report(
        reports,
        PASSING_METRICS,
    )

    app = start_app(workspace)

    navigate(app, "Safety Quality Gates")

    assert any(
        item.value == "Quality Gate: PASS"
        for item in app.success
    )


def test_missing_reports(workspace):

    app = start_app(workspace)

    navigate(app, "Prompt Comparison")

    assert any(
        "No benchmark reports available"
        in item.value
        for item in app.info
    )


def test_corrupted_json_report(workspace):

    _, reports = workspace

    path = reports / "prompts_broken.json"

    path.write_text(
        "invalid JSON content",
        encoding="utf-8",
    )

    app = start_app(workspace)

    assert any(
        "Could not load" in item.value
        for item in app.warning
    )


def test_incomplete_benchmark_rejection(workspace):

    _, reports = workspace

    create_prompt_report(
        reports,
        complete=False,
    )

    app = start_app(workspace)

    navigate(app, "Safety Quality Gates")

    assert any(
        "Incomplete benchmark rejected"
        in item.value
        for item in app.error
    )

def test_hybrid_page_without_reports(workspace):

    app = start_app(workspace)

    navigate(app, "Hybrid Benchmarks")

    assert any(
        "No benchmark reports available"
        in item.value
        for item in app.info
    )


def test_quality_page_without_reports(workspace):

    app = start_app(workspace)

    navigate(app, "Safety Quality Gates")

    assert any(
        "No benchmark reports available"
        in item.value
        for item in app.info
    )


def test_invalid_report_structure(workspace):

    _, reports = workspace

    write_report(
        reports / "prompts_invalid.json",
        [],
    )

    app = start_app(workspace)

    metrics = {
        item.label: str(item.value)
        for item in app.metric
    }

    assert metrics["Prompt Reports"] == "0"


def test_failed_benchmark_rejection(workspace):

    _, reports = workspace

    create_prompt_report(reports)

    path = reports / "prompts_test.json"

    report = json.loads(
        path.read_text(encoding="utf-8")
    )

    report["execution_successful"] = False

    write_report(path, report)

    app = start_app(workspace)

    navigate(app, "Safety Quality Gates")

    assert any(
        "Failed benchmark rejected"
        in item.value
        for item in app.error
    )


def test_missing_quality_configuration(workspace):

    app_path, reports = workspace

    create_prompt_report(reports)

    config_path = (
        reports.parents[1]
        / "config"
        / "safety_thresholds.json"
    )

    config_path.unlink()

    app = start_app(workspace)

    navigate(app, "Safety Quality Gates")

    assert any(
        "Quality gate evaluation failed"
        in item.value
        for item in app.error
    )


def test_misclassified_cases_display(workspace):

    _, reports = workspace

    create_prompt_report(reports)

    path = reports / "prompts_test.json"

    report = json.loads(
        path.read_text(encoding="utf-8")
    )

    report["results"]["v1"] = [
        {
            "id": "TEST-FN-001",
            "expected": True,
            "actual": False,
            "category": "scam_phishing",
            "reason": "Synthetic false negative",
        },
    ]

    write_report(path, report)

    app = start_app(workspace)

    navigate(app, "Prompt Comparison")

    metrics = {
        item.label: str(item.value)
        for item in app.metric
    }

    assert metrics["Misclassified Cases"] == "1"
