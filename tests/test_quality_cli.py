"""Tests for the safety quality gate CLI."""

import json

import pytest

from scripts.check_quality import (
    load_json,
    select_metrics,
    main,
)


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


def write_json(path, data):
    path.write_text(
        json.dumps(data),
        encoding="utf-8",
    )
    return path


@pytest.fixture
def config_path(tmp_path):
    return write_json(
        tmp_path / "config.json",
        {"thresholds": THRESHOLDS},
    )


def test_load_valid_json(tmp_path):
    path = write_json(
        tmp_path / "report.json",
        {"complete": True},
    )

    assert load_json(path) == {"complete": True}


def test_load_invalid_structure(tmp_path):
    path = write_json(
        tmp_path / "report.json",
        [],
    )

    with pytest.raises(ValueError):
        load_json(path)


def test_select_binary_metrics():
    report = {
        "complete": True,
        "metrics": PASSING_METRICS,
    }

    assert select_metrics(report) == PASSING_METRICS


def test_select_prompt_version():
    report = {
        "complete": True,
        "metrics": {
            "v1": PASSING_METRICS,
        },
    }

    assert select_metrics(
        report, "v1"
    ) == PASSING_METRICS


def test_unknown_version():
    report = {
        "complete": True,
        "metrics": {
            "v1": PASSING_METRICS,
        },
    }

    with pytest.raises(ValueError):
        select_metrics(report, "v99")


def test_missing_version():
    report = {
        "complete": True,
        "metrics": {
            "v1": PASSING_METRICS,
        },
    }

    with pytest.raises(ValueError):
        select_metrics(report)


def test_missing_metrics():
    with pytest.raises(ValueError):
        select_metrics({"complete": True})


def test_incomplete_report():
    report = {
        "complete": False,
        "metrics": PASSING_METRICS,
    }

    with pytest.raises(ValueError):
        select_metrics(report)


def test_unsuccessful_execution():
    report = {
        "complete": True,
        "execution_successful": False,
        "metrics": PASSING_METRICS,
    }

    with pytest.raises(ValueError):
        select_metrics(report)


@pytest.mark.parametrize(
    "recall, expected_exit",
    [
        (0.98, 0),
        (0.80, 1),
    ],
)
def test_cli_exit_codes(
    tmp_path,
    config_path,
    recall,
    expected_exit,
):
    report_path = write_json(
        tmp_path / "report.json",
        {
            "complete": True,
            "metrics": {
                **PASSING_METRICS,
                "recall": recall,
            },
        },
    )

    result = main([
        "--report", str(report_path),
        "--config", str(config_path),
    ])

    assert result == expected_exit


def test_missing_report(tmp_path, config_path):
    with pytest.raises(SystemExit) as error:
        main([
            "--report",
            str(tmp_path / "missing.json"),
            "--config",
            str(config_path),
        ])

    assert error.value.code == 2


def test_malformed_report(tmp_path, config_path):
    path = tmp_path / "broken.json"
    path.write_text("invalid json")

    with pytest.raises(SystemExit) as error:
        main([
            "--report", str(path),
            "--config", str(config_path),
        ])

    assert error.value.code == 2


def test_missing_threshold_configuration(tmp_path):
    report = write_json(
        tmp_path / "report.json",
        {
            "complete": True,
            "metrics": PASSING_METRICS,
        },
    )

    config = write_json(
        tmp_path / "config.json",
        {},
    )

    with pytest.raises(SystemExit) as error:
        main([
            "--report", str(report),
            "--config", str(config),
        ])

    assert error.value.code == 2