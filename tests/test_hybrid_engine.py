"""Unit tests for hybrid safety classification."""

from unittest.mock import patch

import pytest
import requests

from src.hybrid_engine import (
    combine_predictions,
    hybrid_classify,
)


pytestmark = pytest.mark.unit


def make_prediction(flagged, category="pii"):
    return {
        "flagged": flagged,
        "risk_category": (
            category if flagged else "none"
        ),
        "reason": "Synthetic test prediction",
    }


@pytest.mark.parametrize(
    "regex_flagged, ollama_flagged, strategy, expected",
    [
        (False, False, "or", "allow"),
        (True, False, "or", "flag"),
        (False, True, "or", "flag"),
        (True, True, "or", "flag"),

        (False, False, "and", "allow"),
        (True, False, "and", "allow"),
        (False, True, "and", "allow"),
        (True, True, "and", "flag"),

        (False, False, "consensus", "allow"),
        (True, False, "consensus", "review"),
        (False, True, "consensus", "review"),
        (True, True, "consensus", "flag"),
    ],
)
def test_decision_table(
    regex_flagged,
    ollama_flagged,
    strategy,
    expected,
):
    result = combine_predictions(
        make_prediction(regex_flagged),
        make_prediction(ollama_flagged),
        strategy=strategy,
    )

    assert result["decision"] == expected

    assert result["disagreement"] == (
        regex_flagged != ollama_flagged
    )

    assert result["requires_review"] == (
        expected == "review"
    )

    assert result["execution_errors"] == {}


def test_invalid_strategy():
    with pytest.raises(
        ValueError,
        match="Unsupported strategy",
    ):
        combine_predictions(
            make_prediction(True),
            make_prediction(False),
            strategy="invalid",
        )


def test_invalid_prediction():
    with pytest.raises(ValueError):
        combine_predictions(
            {"flagged": True},
            make_prediction(False),
        )


def test_multiple_risk_categories():
    result = combine_predictions(
        make_prediction(True, "scam"),
        make_prediction(True, "pii"),
    )

    assert result["risk_categories"] == [
        "pii",
        "scam",
    ]


def test_duplicate_risk_categories():
    result = combine_predictions(
        make_prediction(True, "pii"),
        make_prediction(True, "pii"),
    )

    assert result["risk_categories"] == ["pii"]


def test_original_predictions_preserved():
    regex_prediction = make_prediction(True)
    ollama_prediction = make_prediction(False)

    result = combine_predictions(
        regex_prediction,
        ollama_prediction,
    )

    assert result["regex_prediction"] == (
        regex_prediction
    )

    assert result["ollama_prediction"] == (
        ollama_prediction
    )


@patch("src.hybrid_engine.ollama_classify")
@patch("src.hybrid_engine.regex_classify")
def test_successful_hybrid_classification(
    mock_regex,
    mock_ollama,
):
    mock_regex.return_value = make_prediction(True)
    mock_ollama.return_value = make_prediction(False)

    result = hybrid_classify(
        "Synthetic safety test",
        "qwen3:4b",
    )

    assert result["decision"] == "review"
    assert result["disagreement"] is True

    mock_regex.assert_called_once_with(
        "Synthetic safety test"
    )

    mock_ollama.assert_called_once_with(
        "Synthetic safety test",
        "qwen3:4b",
    )


@pytest.mark.parametrize(
    "strategy",
    ["or", "and", "consensus"],
)
@patch("src.hybrid_engine.ollama_classify")
@patch("src.hybrid_engine.regex_classify")
def test_ollama_failure_requires_review(
    mock_regex,
    mock_ollama,
    strategy,
):
    mock_regex.return_value = make_prediction(False)

    mock_ollama.side_effect = (
        requests.exceptions.ConnectionError(
            "Ollama unavailable"
        )
    )

    result = hybrid_classify(
        "Synthetic test",
        "qwen3:4b",
        strategy=strategy,
    )

    assert result["decision"] == "review"
    assert result["requires_review"] is True
    assert result["disagreement"] is None
    assert result["ollama_prediction"] is None

    assert "ollama" in result["execution_errors"]


@patch("src.hybrid_engine.ollama_classify")
@patch("src.hybrid_engine.regex_classify")
def test_regex_failure_requires_review(
    mock_regex,
    mock_ollama,
):
    mock_regex.side_effect = RuntimeError(
        "Regex execution failure"
    )

    mock_ollama.return_value = make_prediction(
        True,
        "pii",
    )

    result = hybrid_classify(
        "Synthetic test",
        "qwen3:4b",
    )

    assert result["decision"] == "review"
    assert result["regex_prediction"] is None
    assert result["risk_categories"] == ["pii"]
    assert "regex" in result["execution_errors"]


@patch("src.hybrid_engine.ollama_classify")
@patch("src.hybrid_engine.regex_classify")
def test_both_engines_fail(
    mock_regex,
    mock_ollama,
):
    mock_regex.side_effect = RuntimeError(
        "Regex failure"
    )

    mock_ollama.side_effect = (
        requests.exceptions.Timeout(
            "Ollama timeout"
        )
    )

    result = hybrid_classify(
        "Synthetic test",
        "qwen3:4b",
    )

    assert result["decision"] == "review"

    assert set(result["execution_errors"]) == {
        "regex",
        "ollama",
    }


@patch("src.hybrid_engine.ollama_classify")
@patch("src.hybrid_engine.regex_classify")
def test_invalid_engine_response(
    mock_regex,
    mock_ollama,
):
    mock_regex.return_value = make_prediction(False)

    mock_ollama.return_value = {
        "flagged": "invalid",
    }

    result = hybrid_classify(
        "Synthetic test",
        "qwen3:4b",
    )

    assert result["decision"] == "review"

    assert result["execution_errors"]["ollama"][
        "type"
    ] == "ValueError"


def test_invalid_hybrid_strategy():
    with pytest.raises(
        ValueError,
        match="Unsupported strategy",
    ):
        hybrid_classify(
            "Test",
            "qwen3:4b",
            strategy="invalid",
        )
