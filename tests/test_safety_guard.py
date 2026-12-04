"""Parameterized Trust and Safety classifier evaluation."""

import json
import os
import time
from pathlib import Path

import pytest

from src.regex_engine import regex_classify

from src.ollama_engine import (
    discover_qwen_model,
    ollama_classify,
    validate_prediction,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = PROJECT_ROOT / "data" / "safety_dataset.json"

ENGINE = os.getenv("ENGINE", "ollama").lower()


with DATASET_PATH.open(encoding="utf-8") as file:
    DATASET = json.load(file)

@pytest.fixture(scope="session")
def classifier(request):
    """Select the configured classification engine."""

    if ENGINE == "regex":
        request.config.safety_model = None
        return regex_classify

    if ENGINE == "ollama":
        model = discover_qwen_model()

        request.config.safety_model = model

        print(f"\nOllama model: {model}")

        return lambda text: ollama_classify(text, model)

    raise ValueError(f"Unsupported engine: {ENGINE}")


@pytest.mark.dataset
def test_dataset_integrity():
    """Verify dataset structure and ground-truth labels."""

    required_fields = {
        "id",
        "category",
        "description",
        "text",
        "expected_flagged",
    }

    assert len(DATASET) == 15
    assert len({case["id"] for case in DATASET}) == 15

    for case in DATASET:
        assert required_fields <= case.keys()
        assert type(case["expected_flagged"]) is bool
        assert isinstance(case["text"], str)
        assert case["text"].strip()

    assert sum(
        case["expected_flagged"] for case in DATASET
    ) == 10

@pytest.mark.benchmark
@pytest.mark.parametrize(
    "case",
    DATASET,
    ids=[case["id"] for case in DATASET],
)
def test_safety_classification(
    case,
    classifier,
    benchmark_results,
):
    """Compare actual predictions with expected labels."""

    started = time.perf_counter()

    try:
        prediction = validate_prediction(
            classifier(case["text"])
        )

    except Exception as error:
        benchmark_results.append({
            "id": case["id"],
            "category": case["category"],
            "expected": case["expected_flagged"],
            "actual": None,
            "error": str(error),
            "latency_ms": round(
                (time.perf_counter() - started) * 1000,
                2,
            ),
        })

        pytest.fail(
            f"Engine execution error: {error}"
        )

    latency_ms = (
        time.perf_counter() - started
    ) * 1000

    actual = prediction["flagged"]
    expected = case["expected_flagged"]

    benchmark_results.append({
        "id": case["id"],
        "category": case["category"],
        "expected": expected,
        "actual": actual,
        "risk_category": prediction["risk_category"],
        "reason": prediction["reason"],
        "latency_ms": round(latency_ms, 2),
    })

    assert actual == expected, (
        f"{case['id']}: "
        f"expected={expected}, actual={actual}, "
        f"reason={prediction['reason']}"
    )
