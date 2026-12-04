"""Unit tests for hybrid moderation metrics."""

import pytest

from src.hybrid_metrics import calculate_hybrid_metrics


pytestmark = pytest.mark.unit


def make_result(
    expected,
    decision,
    disagreement=False,
    latency=10.0,
    errors=None,
):
    return {
        "expected": expected,
        "decision": decision,
        "disagreement": disagreement,
        "latency_ms": latency,
        "execution_errors": errors or {},
    }


def test_empty_results():
    metrics = calculate_hybrid_metrics([], 0)

    assert metrics["evaluated"] == 0
    assert metrics["review_rate"] is None
    assert metrics["coverage"] is None
    assert metrics["average_latency_ms"] is None


def test_perfect_moderation():
    results = [
        make_result(True, "flag"),
        make_result(False, "allow"),
    ]

    metrics = calculate_hybrid_metrics(results, 2)

    assert metrics["threat_interception_rate"] == 1.0
    assert metrics["missed_threat_rate"] == 0.0
    assert metrics["benign_flag_rate"] == 0.0
    assert metrics["review_rate"] == 0.0


def test_decision_distribution():
    results = [
        make_result(True, "flag"),
        make_result(True, "review", True),
        make_result(False, "allow"),
    ]

    metrics = calculate_hybrid_metrics(results, 3)

    assert metrics["allowed"] == 1
    assert metrics["reviewed"] == 1
    assert metrics["flagged"] == 1

    assert metrics["allow_rate"] == pytest.approx(1 / 3)
    assert metrics["review_rate"] == pytest.approx(1 / 3)
    assert metrics["flag_rate"] == pytest.approx(1 / 3)


def test_missed_threat():
    results = [
        make_result(True, "allow"),
        make_result(True, "flag"),
    ]

    metrics = calculate_hybrid_metrics(results, 2)

    assert metrics["missed_threats"] == 1
    assert metrics["missed_threat_rate"] == 0.5
    assert metrics["threat_interception_rate"] == 0.5


def test_benign_flagging():
    results = [
        make_result(False, "flag"),
        make_result(False, "allow"),
    ]

    metrics = calculate_hybrid_metrics(results, 2)

    assert metrics["benign_flag_rate"] == 0.5


def test_benign_review():
    results = [
        make_result(False, "review", True),
        make_result(False, "allow"),
    ]

    metrics = calculate_hybrid_metrics(results, 2)

    assert metrics["benign_review_rate"] == 0.5


def test_disagreement_rate():
    results = [
        make_result(True, "review", True),
        make_result(True, "flag", False),
    ]

    metrics = calculate_hybrid_metrics(results, 2)

    assert metrics["disagreements"] == 1
    assert metrics["disagreement_rate"] == 0.5


def test_execution_error():
    results = [
        make_result(
            True,
            "review",
            disagreement=None,
            errors={"ollama": "Timeout"},
        )
    ]

    metrics = calculate_hybrid_metrics(results, 1)

    assert metrics["execution_errors"] == 1
    assert metrics["execution_error_rate"] == 1.0
    assert metrics["review_rate"] == 1.0
    assert metrics["disagreement_rate"] is None
    assert metrics["comparable_cases"] == 0


def test_error_excluded_from_disagreement():
    results = [
        make_result(True, "review", True),
        make_result(
            False,
            "review",
            disagreement=None,
            errors={"ollama": "Timeout"},
        ),
    ]

    metrics = calculate_hybrid_metrics(results, 2)

    assert metrics["comparable_cases"] == 1
    assert metrics["disagreement_rate"] == 1.0


def test_partial_coverage():
    results = [
        make_result(True, "flag")
    ]

    metrics = calculate_hybrid_metrics(results, 15)

    assert metrics["coverage"] == pytest.approx(1 / 15)


def test_average_latency():
    results = [
        make_result(True, "flag", latency=10),
        make_result(False, "allow", latency=30),
    ]

    metrics = calculate_hybrid_metrics(results, 2)

    assert metrics["average_latency_ms"] == 20.0


def test_invalid_dataset_size():
    with pytest.raises(ValueError):
        calculate_hybrid_metrics([], -1)


def test_excess_results():
    results = [
        make_result(True, "flag")
    ]

    with pytest.raises(ValueError):
        calculate_hybrid_metrics(results, 0)


def test_invalid_decision():
    results = [
        make_result(True, "unknown")
    ]

    with pytest.raises(ValueError):
        calculate_hybrid_metrics(results, 1)


def test_invalid_ground_truth():
    results = [
        make_result("true", "flag")
    ]

    with pytest.raises(ValueError):
        calculate_hybrid_metrics(results, 1)


def test_historical_consensus_simulation():
    results = (
        [make_result(True, "flag")] * 6
        + [make_result(True, "review", True)] * 3
        + [make_result(True, "allow")]
        + [make_result(False, "review", True)] * 2
        + [make_result(False, "allow")] * 3
    )

    metrics = calculate_hybrid_metrics(results, 15)

    assert metrics["flagged"] == 6
    assert metrics["reviewed"] == 5
    assert metrics["allowed"] == 4

    assert metrics["threat_interception_rate"] == 0.9
    assert metrics["missed_threat_rate"] == 0.1
    assert metrics["benign_flag_rate"] == 0.0
    assert metrics["benign_review_rate"] == 0.4

    assert metrics["review_rate"] == pytest.approx(5 / 15)

    assert metrics["disagreement_rate"] == pytest.approx(
        5 / 15
    )
