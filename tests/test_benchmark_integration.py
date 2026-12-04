"""Integration tests for benchmark execution workflows."""

import json
import sys
from unittest.mock import Mock

import pytest

from scripts import benchmark_hybrid
from scripts import benchmark_prompts


pytestmark = pytest.mark.unit


DATASET = [
    {
        "id": "TEST-001",
        "category": "scam_phishing",
        "description": "Synthetic threat",
        "text": "Synthetic threat description",
        "expected_flagged": True,
    },
    {
        "id": "TEST-002",
        "category": "benign_false_positive",
        "description": "Synthetic benign case",
        "text": "Hello everyone",
        "expected_flagged": False,
    },
]


def make_prediction(text):
    flagged = text == DATASET[0]["text"]

    return {
        "flagged": flagged,
        "risk_category": "scam" if flagged else "none",
        "reason": "Synthetic test prediction",
    }


@pytest.fixture
def dataset_path(tmp_path):
    path = tmp_path / "dataset.json"

    path.write_text(
        json.dumps(DATASET),
        encoding="utf-8",
    )

    return path


def prepare_runner(
    monkeypatch,
    module,
    dataset_path,
    tmp_path,
):
    reports_dir = tmp_path / "reports"

    monkeypatch.setattr(
        module,
        "REPORTS_DIR",
        reports_dir,
    )

    monkeypatch.setattr(
        module,
        "discover_qwen_model",
        lambda: "qwen3:4b",
    )

    monkeypatch.setattr(
        sys,
        "argv",
        [
            module.__name__,
            "--dataset",
            str(dataset_path),
        ],
    )

    return reports_dir


def read_report(reports_dir, pattern):
    files = list(reports_dir.glob(pattern))

    assert len(files) == 1

    return json.loads(
        files[0].read_text(encoding="utf-8")
    )


def test_prompt_benchmark_success(
    monkeypatch,
    dataset_path,
    tmp_path,
):
    reports_dir = prepare_runner(
        monkeypatch,
        benchmark_prompts,
        dataset_path,
        tmp_path,
    )

    mock_classifier = Mock(
        side_effect=lambda text, model, prompt_version:
        make_prediction(text)
    )

    monkeypatch.setattr(
        benchmark_prompts,
        "ollama_classify",
        mock_classifier,
    )

    assert benchmark_prompts.main() == 0

    report = read_report(
        reports_dir,
        "prompts_*.json",
    )

    assert report["complete"] is True
    assert report["model"] == "qwen3:4b"

    assert mock_classifier.call_count == (
        len(DATASET) * len(benchmark_prompts.VERSIONS)
    )

    for version in benchmark_prompts.VERSIONS:
        metrics = report["metrics"][version]

        assert metrics["recall"] == 1.0
        assert metrics["accuracy"] == 1.0
        assert metrics["execution_errors"] == 0


def test_prompt_benchmark_execution_failure(
    monkeypatch,
    dataset_path,
    tmp_path,
):
    reports_dir = prepare_runner(
        monkeypatch,
        benchmark_prompts,
        dataset_path,
        tmp_path,
    )

    mock_classifier = Mock(
        side_effect=RuntimeError(
            "Synthetic API failure"
        )
    )

    monkeypatch.setattr(
        benchmark_prompts,
        "ollama_classify",
        mock_classifier,
    )

    assert benchmark_prompts.main() == 1

    report = read_report(
        reports_dir,
        "prompts_*.json",
    )

    assert report["complete"] is False

    for version in benchmark_prompts.VERSIONS:
        assert report["metrics"][version][
            "execution_errors"
        ] == len(DATASET)


def test_hybrid_benchmark_success(
    monkeypatch,
    dataset_path,
    tmp_path,
):
    reports_dir = prepare_runner(
        monkeypatch,
        benchmark_hybrid,
        dataset_path,
        tmp_path,
    )

    def fake_hybrid(text, model, strategy):
        prediction = make_prediction(text)

        return {
            "regex_prediction": prediction,
            "ollama_prediction": prediction,
            "execution_errors": {},
        }

    mock_classifier = Mock(
        side_effect=fake_hybrid
    )

    monkeypatch.setattr(
        benchmark_hybrid,
        "hybrid_classify",
        mock_classifier,
    )

    assert benchmark_hybrid.main() == 0

    report = read_report(
        reports_dir,
        "hybrid_*.json",
    )

    assert report["complete"] is True
    assert report["execution_successful"] is True

    assert mock_classifier.call_count == len(DATASET)

    for strategy in benchmark_hybrid.STRATEGIES:
        metrics = report["metrics"][strategy]

        assert metrics["threat_interception_rate"] == 1.0
        assert metrics["missed_threats"] == 0
        assert metrics["execution_errors"] == 0


def test_hybrid_benchmark_execution_failure(
    monkeypatch,
    dataset_path,
    tmp_path,
):
    reports_dir = prepare_runner(
        monkeypatch,
        benchmark_hybrid,
        dataset_path,
        tmp_path,
    )

    def failed_hybrid(text, model, strategy):
        return {
            "decision": "review",
            "strategy": strategy,
            "disagreement": None,
            "risk_categories": [],
            "requires_review": True,
            "regex_prediction": make_prediction(text),
            "ollama_prediction": None,
            "execution_errors": {
                "ollama": {
                    "type": "Timeout",
                    "message": "Synthetic timeout",
                },
            },
        }

    monkeypatch.setattr(
        benchmark_hybrid,
        "hybrid_classify",
        failed_hybrid,
    )

    assert benchmark_hybrid.main() == 1

    report = read_report(
        reports_dir,
        "hybrid_*.json",
    )

    assert report["complete"] is True
    assert report["execution_successful"] is False

    for strategy in benchmark_hybrid.STRATEGIES:
        metrics = report["metrics"][strategy]

        assert metrics["review_rate"] == 1.0
        assert metrics["execution_errors"] == len(DATASET)


@pytest.mark.parametrize(
    "module",
    [benchmark_hybrid, benchmark_prompts],
    ids=["hybrid", "prompts"],
)
@pytest.mark.parametrize(
    "content",
    ["", "invalid json", "[]", "{}"],
)
def test_invalid_dataset(
    monkeypatch,
    tmp_path,
    module,
    content,
):
    path = tmp_path / "invalid.json"

    path.write_text(
        content,
        encoding="utf-8",
    )

    reports_dir = prepare_runner(
        monkeypatch,
        module,
        path,
        tmp_path,
    )

    mock_discover = Mock()

    monkeypatch.setattr(
        module,
        "discover_qwen_model",
        mock_discover,
    )

    with pytest.raises(SystemExit) as error:
        module.main()

    assert error.value.code == 2

    mock_discover.assert_not_called()

    assert not reports_dir.exists()


@pytest.mark.parametrize(
    "module",
    [benchmark_hybrid, benchmark_prompts],
    ids=["hybrid", "prompts"],
)
def test_missing_dataset(
    monkeypatch,
    tmp_path,
    module,
):
    prepare_runner(
        monkeypatch,
        module,
        tmp_path / "missing.json",
        tmp_path,
    )

    with pytest.raises(SystemExit) as error:
        module.main()

    assert error.value.code == 2


@pytest.mark.parametrize(
    "cases",
    [
        [123],
        [{"id": "TEST-001"}],
        [{**DATASET[0], "text": ""}],
        [{**DATASET[0], "expected_flagged": "true"}],
        [DATASET[0], DATASET[0]],
    ],
    ids=[
        "invalid-case-type",
        "missing-fields",
        "empty-text",
        "invalid-label",
        "duplicate-id",
    ],
)
def test_hybrid_dataset_validation(
    monkeypatch,
    tmp_path,
    cases,
):
    path = tmp_path / "invalid_cases.json"

    path.write_text(
        json.dumps(cases),
        encoding="utf-8",
    )

    prepare_runner(
        monkeypatch,
        benchmark_hybrid,
        path,
        tmp_path,
    )

    mock_discover = Mock()

    monkeypatch.setattr(
        benchmark_hybrid,
        "discover_qwen_model",
        mock_discover,
    )

    with pytest.raises(SystemExit) as error:
        benchmark_hybrid.main()

    assert error.value.code == 2

    mock_discover.assert_not_called()