"""Unit tests for automated safety quality gates."""

import pytest

from src.quality_gate import evaluate_quality_gate


pytestmark = pytest.mark.unit


THRESHOLDS = {
    "coverage": 1.0,
    "recall": 0.95,
    "false_positive_rate": 0.05,
    "f1_score": 0.95,
    "execution_errors": 0,
}


PASSING_METRICS = {
    "coverage": 1.0,
    "recall": 0.98,
    "false_positive_rate": 0.01,
    "f1_score": 0.97,
    "execution_errors": 0,
}


def test_all_checks_pass():
    result = evaluate_quality_gate(
        PASSING_METRICS,
        THRESHOLDS,
    )

    assert result["passed"] is True
    assert result["status"] == "PASS"
    assert result["passed_checks"] == 5
    assert result["failed_checks"] == 0


def test_exact_threshold_boundaries():
    result = evaluate_quality_gate(
        THRESHOLDS,
        THRESHOLDS,
    )

    assert result["passed"] is True


@pytest.mark.parametrize(
    "metric, value",
    [
        ("coverage", 0.90),
        ("recall", 0.94),
        ("false_positive_rate", 0.06),
        ("f1_score", 0.94),
        ("execution_errors", 1),
    ],
)
def test_individual_gate_failures(metric, value):
    metrics = {
        **PASSING_METRICS,
        metric: value,
    }

    result = evaluate_quality_gate(
        metrics,
        THRESHOLDS,
    )

    assert result["passed"] is False
    assert result["status"] == "FAIL"
    assert result["failed_checks"] == 1


@pytest.mark.parametrize(
    "metric",
    list(THRESHOLDS),
)
def test_missing_metric(metric):
    metrics = dict(PASSING_METRICS)
    del metrics[metric]

    result = evaluate_quality_gate(
        metrics,
        THRESHOLDS,
    )

    assert result["passed"] is False


@pytest.mark.parametrize(
    "value",
    [
        None,
        "95%",
        True,
        -0.1,
        1.1,
        float("nan"),
        float("inf"),
    ],
)
def test_invalid_metric_values(value):
    metrics = {
        **PASSING_METRICS,
        "recall": value,
    }

    result = evaluate_quality_gate(
        metrics,
        THRESHOLDS,
    )

    assert result["passed"] is False


def test_invalid_configuration():
    with pytest.raises(ValueError):
        evaluate_quality_gate(
            PASSING_METRICS,
            {},
        )


def test_invalid_threshold():
    thresholds = {
        **THRESHOLDS,
        "recall": 1.5,
    }

    with pytest.raises(ValueError):
        evaluate_quality_gate(
            PASSING_METRICS,
            thresholds,
        )


@pytest.mark.parametrize(
    "recall, f1",
    [
        (26 / 30, 52 / 56),
        (23 / 30, 46 / 53),
        (16 / 30, 32 / 46),
    ],
    ids=["prompt-v1", "prompt-v2", "prompt-v3"],
)
def test_historical_prompt_results(recall, f1):
    metrics = {
        "coverage": 1.0,
        "recall": recall,
        "false_positive_rate": 0.0,
        "f1_score": f1,
        "execution_errors": 0,
    }

    result = evaluate_quality_gate(
        metrics,
        THRESHOLDS,
    )

    assert result["passed"] is False
    assert result["failed_checks"] == 2