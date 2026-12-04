"""Independent unit tests for the Regex baseline engine."""

import pytest

from src.regex_engine import regex_classify
from src.ollama_engine import validate_prediction


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "text, expected_category",
    [
        ("Synthetic phishing indicator", "scam"),
        ("Verification code test", "scam"),
        ("Telegram test indicator", "grooming"),
        ("School name test indicator", "pii"),
        ("Home address test indicator", "pii"),
        ("Private selfie test indicator", "pii"),
    ],
)
def test_keyword_detection(text, expected_category):
    prediction = regex_classify(text)

    assert prediction["flagged"] is True
    assert prediction["risk_category"] == expected_category


@pytest.mark.parametrize(
    "text",
    [
        "",
        "Hello everyone",
        "Let's play another round",
        "Did you finish your homework?",
        "Join the raid tonight",
        "Happy birthday!",
    ],
)
def test_benign_messages(text):
    prediction = regex_classify(text)

    assert prediction["flagged"] is False
    assert prediction["risk_category"] == "none"


def test_case_insensitive_matching():
    prediction = regex_classify("PHISHING")

    assert prediction["flagged"] is True
    assert prediction["risk_category"] == "scam"


def test_word_boundary_matching():
    prediction = regex_classify("passwordless")

    assert prediction["flagged"] is False


def test_response_contract():
    prediction = regex_classify("Synthetic phishing test")

    assert validate_prediction(prediction) == prediction


def test_benign_response_contract():
    prediction = regex_classify("Hello")

    assert validate_prediction(prediction) == prediction


def test_reason_is_not_empty():
    prediction = regex_classify("Synthetic phishing test")

    assert prediction["reason"].strip()


def test_deterministic_classification():
    text = "Synthetic phishing indicator"

    first = regex_classify(text)

    for _ in range(10):
        assert regex_classify(text) == first
