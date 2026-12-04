"""Tests for the comparative hybrid benchmark runner."""

from unittest.mock import patch

import pytest

from scripts.benchmark_hybrid import evaluate_case


pytestmark = pytest.mark.unit


CASE = {
    "id": "TEST-001",
    "category": "pii_solicitation",
    "text": "Synthetic safety test",
    "expected_flagged": True,
}


FLAGGED = {
    "flagged": True,
    "risk_category": "pii",
    "reason": "Synthetic risk indicator",
}


BENIGN = {
    "flagged": False,
    "risk_category": "none",
    "reason": "No risk identified",
}


@patch("scripts.benchmark_hybrid.hybrid_classify")
def test_shared_classifier_execution(mock_hybrid):
    mock_hybrid.return_value = {
        "regex_prediction": FLAGGED,
        "ollama_prediction": BENIGN,
        "execution_errors": {},
    }

    results = evaluate_case(CASE, "qwen3:4b")

    mock_hybrid.assert_called_once_with(
        CASE["text"],
        "qwen3:4b",
        strategy="consensus",
    )

    assert results["or"]["decision"] == "flag"
    assert results["and"]["decision"] == "allow"
    assert results["consensus"]["decision"] == "review"


@patch("scripts.benchmark_hybrid.hybrid_classify")
def test_benchmark_preserves_ground_truth(mock_hybrid):
    mock_hybrid.return_value = {
        "regex_prediction": FLAGGED,
        "ollama_prediction": FLAGGED,
        "execution_errors": {},
    }

    results = evaluate_case(CASE, "qwen3:4b")

    for strategy, result in results.items():
        assert result["id"] == CASE["id"]
        assert result["category"] == CASE["category"]
        assert result["expected"] is True
        assert result["strategy"] == strategy
        assert result["decision"] == "flag"
        assert result["latency_ms"] >= 0


@patch("scripts.benchmark_hybrid.hybrid_classify")
def test_benchmark_handles_engine_failure(mock_hybrid):
    mock_hybrid.return_value = {
        "decision": "review",
        "strategy": "consensus",
        "disagreement": None,
        "risk_categories": ["pii"],
        "requires_review": True,
        "regex_prediction": FLAGGED,
        "ollama_prediction": None,
        "execution_errors": {
            "ollama": {
                "type": "Timeout",
                "message": "Synthetic timeout",
            },
        },
    }

    results = evaluate_case(CASE, "qwen3:4b")

    for strategy, result in results.items():
        assert result["decision"] == "review"
        assert result["requires_review"] is True
        assert result["strategy"] == strategy
        assert "ollama" in result["execution_errors"]
        assert result["disagreement"] is None
