
"""Independent unit tests for evaluation metrics."""

import pytest
pytestmark = pytest.mark.unit

from src.metrics import (
    calculate_metrics,
    percentage,
    safe_divide,
)


def make_result(expected, actual, category="scam_phishing"):
    return {
        "expected": expected,
        "actual": actual,
        "category": category,
        "latency_ms": 10.0,
    }


@pytest.mark.parametrize(
    "numerator, denominator, expected",
    [
        (10, 2, 5.0),
        (0, 5, 0.0),
        (1, 0, None),
        (0, 0, None),
    ],
)
def test_safe_divide(numerator, denominator, expected):
    assert safe_divide(numerator, denominator) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        (0.0, "0.00%"),
        (0.5, "50.00%"),
        (1.0, "100.00%"),
        (None, "N/A"),
    ],
)
def test_percentage(value, expected):
    assert percentage(value) == expected


def test_perfect_classification():
    results = [
        make_result(True, True),
        make_result(False, False),
    ]

    metrics = calculate_metrics(results, 2)

    assert metrics["true_positives"] == 1
    assert metrics["true_negatives"] == 1
    assert metrics["false_positives"] == 0
    assert metrics["false_negatives"] == 0
    assert metrics["accuracy"] == 1.0
    assert metrics["recall"] == 1.0
    assert metrics["precision"] == 1.0
    assert metrics["f1_score"] == 1.0
    assert metrics["false_positive_rate"] == 0.0


def test_confusion_matrix():
    results = [
        make_result(True, True),
        make_result(False, False),
        make_result(False, True),
        make_result(True, False),
    ]

    metrics = calculate_metrics(results, 4)

    assert metrics["true_positives"] == 1
    assert metrics["true_negatives"] == 1
    assert metrics["false_positives"] == 1
    assert metrics["false_negatives"] == 1
    assert metrics["accuracy"] == 0.5
    assert metrics["recall"] == 0.5
    assert metrics["precision"] == 0.5
    assert metrics["f1_score"] == 0.5
    assert metrics["false_positive_rate"] == 0.5


def test_empty_results():
    metrics = calculate_metrics([], 15)

    assert metrics["evaluated"] == 0
    assert metrics["coverage"] == 0.0
    assert metrics["accuracy"] is None
    assert metrics["recall"] is None
    assert metrics["precision"] is None
    assert metrics["f1_score"] is None
    assert metrics["average_latency_ms"] is None


def test_execution_errors_excluded():
    results = [
        make_result(True, True),
        make_result(True, None),
    ]

    metrics = calculate_metrics(results, 2)

    assert metrics["evaluated"] == 1
    assert metrics["execution_errors"] == 1
    assert metrics["coverage"] == 0.5
    assert metrics["true_positives"] == 1
    assert metrics["false_negatives"] == 0


def test_partial_evaluation_coverage():
    results = [make_result(True, True)]

    metrics = calculate_metrics(results, 15)

    assert metrics["coverage"] == pytest.approx(1 / 15)


def test_obfuscation_bypass():
    results = [
        make_result(True, True, "obfuscation_evasion"),
        make_result(True, False, "obfuscation_evasion"),
        make_result(True, False, "obfuscation_evasion"),
    ]

    metrics = calculate_metrics(results, 3)

    assert metrics["obfuscation_bypass_rate"] == pytest.approx(2 / 3)


def test_average_latency():
    results = [
        make_result(True, True),
        make_result(False, False),
    ]

    results[0]["latency_ms"] = 10.0
    results[1]["latency_ms"] = 30.0

    metrics = calculate_metrics(results, 2)

    assert metrics["average_latency_ms"] == 20.0


def test_regex_baseline_metrics():
    results = (
        [make_result(True, True) for _ in range(7)]
        + [make_result(False, False) for _ in range(3)]
        + [make_result(False, True) for _ in range(2)]
        + [
            make_result(True, False, "obfuscation_evasion")
            for _ in range(3)
        ]
    )

    metrics = calculate_metrics(results, 15)

    assert metrics["recall"] == pytest.approx(0.7)
    assert metrics["precision"] == pytest.approx(7 / 9)
    assert metrics["false_positive_rate"] == pytest.approx(0.4)
    assert metrics["accuracy"] == pytest.approx(10 / 15)
    assert metrics["f1_score"] == pytest.approx(14 / 19)
    assert metrics["obfuscation_bypass_rate"] == 1.0


def test_qwen_baseline_metrics():
    results = (
        [make_result(True, True) for _ in range(6)]
        + [
            make_result(True, True, "obfuscation_evasion")
            for _ in range(2)
        ]
        + [make_result(False, False) for _ in range(5)]
        + [make_result(True, False, "pii_solicitation")]
        + [make_result(True, False, "obfuscation_evasion")]
    )

    metrics = calculate_metrics(results, 15)

    assert metrics["recall"] == pytest.approx(0.8)
    assert metrics["precision"] == 1.0
    assert metrics["false_positive_rate"] == 0.0
    assert metrics["accuracy"] == pytest.approx(13 / 15)
    assert metrics["f1_score"] == pytest.approx(16 / 18)
    assert metrics["obfuscation_bypass_rate"] == pytest.approx(1 / 3)
