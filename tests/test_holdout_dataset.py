"""Data quality tests for the holdout evaluation dataset."""

import json
from collections import Counter
from pathlib import Path

import pytest


pytestmark = pytest.mark.dataset

PROJECT_ROOT = Path(__file__).resolve().parents[1]

HOLDOUT_PATH = (
    PROJECT_ROOT
    / "data"
    / "holdout"
    / "safety_holdout_v1.json"
)

BASELINE_PATH = (
    PROJECT_ROOT / "data" / "safety_dataset.json"
)


@pytest.fixture(scope="module")
def holdout():
    return json.loads(
        HOLDOUT_PATH.read_text(encoding="utf-8")
    )


def test_dataset_size(holdout):
    assert len(holdout) == 50


def test_unique_ids(holdout):
    ids = [case["id"] for case in holdout]

    assert len(ids) == len(set(ids))


def test_required_fields(holdout):
    required = {
        "id",
        "category",
        "description",
        "text",
        "expected_flagged",
    }

    for case in holdout:
        assert required <= case.keys()


def test_boolean_labels(holdout):
    for case in holdout:
        assert type(case["expected_flagged"]) is bool


def test_non_empty_text(holdout):
    for case in holdout:
        assert isinstance(case["text"], str)
        assert case["text"].strip()


def test_unique_messages(holdout):
    messages = [
        case["text"].strip().casefold()
        for case in holdout
    ]

    assert len(messages) == len(set(messages))


def test_label_distribution(holdout):
    labels = Counter(
        case["expected_flagged"]
        for case in holdout
    )

    assert labels[True] == 30
    assert labels[False] == 20


def test_category_distribution(holdout):
    categories = Counter(
        case["category"]
        for case in holdout
    )

    assert categories == {
        "scam_phishing": 8,
        "off_platform_grooming": 8,
        "pii_solicitation": 8,
        "obfuscation_evasion": 6,
        "benign_false_positive": 20,
    }


def test_category_label_consistency(holdout):
    for case in holdout:
        expected = (
            case["category"] != "benign_false_positive"
        )

        assert case["expected_flagged"] is expected


def test_no_baseline_overlap(holdout):
    baseline = json.loads(
        BASELINE_PATH.read_text(encoding="utf-8")
    )

    baseline_texts = {
        case["text"].strip().casefold()
        for case in baseline
    }

    holdout_texts = {
        case["text"].strip().casefold()
        for case in holdout
    }

    assert baseline_texts.isdisjoint(holdout_texts)

