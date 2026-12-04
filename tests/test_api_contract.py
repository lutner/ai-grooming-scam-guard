
"""Unit and contract tests for the Ollama integration."""

import json
from unittest.mock import Mock, patch

import pytest
import requests
pytestmark = pytest.mark.contract

from src.ollama_engine import (
    discover_qwen_model,
    ollama_classify,
    validate_prediction,
)


VALID_PREDICTION = {
    "flagged": True,
    "risk_category": "pii",
    "reason": "Potential privacy risk",
}


def make_response(payload):
    response = Mock()
    response.json.return_value = payload
    response.raise_for_status.return_value = None
    return response


def test_valid_prediction():
    assert validate_prediction(
        VALID_PREDICTION
    ) == VALID_PREDICTION


def test_valid_benign_prediction():
    prediction = {
        "flagged": False,
        "risk_category": "none",
        "reason": "Benign conversation",
    }

    assert validate_prediction(
        prediction
    ) == prediction


@pytest.mark.parametrize(
    "prediction",
    [
        None,
        [],
        "invalid",
        {},
        {"flagged": True},
        {
            **VALID_PREDICTION,
            "flagged": "true",
        },
        {
            **VALID_PREDICTION,
            "flagged": 1,
        },
        {
            **VALID_PREDICTION,
            "risk_category": "unknown",
        },
        {
            **VALID_PREDICTION,
            "risk_category": [],
        },
        {
            **VALID_PREDICTION,
            "reason": None,
        },
        {
            **VALID_PREDICTION,
            "reason": "",
        },
        {
            **VALID_PREDICTION,
            "reason": "   ",
        },
        {
            **VALID_PREDICTION,
            "flagged": False,
        },
        {
            **VALID_PREDICTION,
            "risk_category": "none",
        },
        {
            **VALID_PREDICTION,
            "unexpected_field": True,
        },
    ],
)
def test_invalid_predictions(prediction):
    with pytest.raises(ValueError):
        validate_prediction(prediction)


@patch("src.ollama_engine.requests.post")
def test_successful_api_response(mock_post):
    mock_post.return_value = make_response({
        "response": json.dumps(VALID_PREDICTION),
    })

    result = ollama_classify(
        "Synthetic safety test",
        "qwen3:4b",
    )

    assert result == VALID_PREDICTION

    mock_post.assert_called_once()

    args, kwargs = mock_post.call_args

    assert args[0] == (
        "http://localhost:11434/api/generate"
    )

    assert kwargs["timeout"] == 180

    payload = kwargs["json"]

    assert payload["model"] == "qwen3:4b"
    assert payload["format"] == "json"
    assert payload["stream"] is False
    assert payload["think"] is False
    assert payload["options"]["temperature"] == 0.0
    assert json.loads(payload["prompt"]) == {
        "message": "Synthetic safety test",
    }


@patch("src.ollama_engine.requests.post")
def test_connection_error(mock_post):
    mock_post.side_effect = (
        requests.exceptions.ConnectionError(
            "Connection refused"
        )
    )

    with pytest.raises(
        requests.exceptions.ConnectionError
    ):
        ollama_classify("Test", "qwen3:4b")


@patch("src.ollama_engine.requests.post")
def test_request_timeout(mock_post):
    mock_post.side_effect = (
        requests.exceptions.Timeout(
            "Request timed out"
        )
    )

    with pytest.raises(
        requests.exceptions.Timeout
    ):
        ollama_classify("Test", "qwen3:4b")


@pytest.mark.parametrize(
    "status_code",
    [400, 404, 500],
)
@patch("src.ollama_engine.requests.post")
def test_http_errors(mock_post, status_code):
    response = make_response({})

    response.status_code = status_code

    response.raise_for_status.side_effect = (
        requests.exceptions.HTTPError(
            f"HTTP {status_code}",
            response=response,
        )
    )

    mock_post.return_value = response

    with pytest.raises(
        requests.exceptions.HTTPError
    ) as error:
        ollama_classify("Test", "qwen3:4b")

    assert error.value.response.status_code == (
        status_code
    )


@patch("src.ollama_engine.requests.post")
def test_malformed_json(mock_post):
    mock_post.return_value = make_response({
        "response": "not valid JSON",
    })

    with pytest.raises(json.JSONDecodeError):
        ollama_classify("Test", "qwen3:4b")


@patch("src.ollama_engine.requests.post")
def test_missing_response_field(mock_post):
    mock_post.return_value = make_response({})

    with pytest.raises(KeyError):
        ollama_classify("Test", "qwen3:4b")


@patch("src.ollama_engine.requests.post")
def test_invalid_response_schema(mock_post):
    mock_post.return_value = make_response({
        "response": json.dumps({
            "flagged": "true",
        }),
    })

    with pytest.raises(ValueError):
        ollama_classify("Test", "qwen3:4b")


@patch("src.ollama_engine.requests.get")
def test_explicit_model_configuration(
    mock_get,
    monkeypatch,
):
    monkeypatch.setenv(
        "OLLAMA_MODEL",
        "qwen3:4b",
    )

    assert discover_qwen_model() == "qwen3:4b"

    mock_get.assert_not_called()


@patch("src.ollama_engine.requests.get")
def test_automatic_model_discovery(
    mock_get,
    monkeypatch,
):
    monkeypatch.delenv(
        "OLLAMA_MODEL",
        raising=False,
    )

    mock_get.return_value = make_response({
        "models": [
            {"name": "qwen3:4b"},
            {"name": "llama3:8b"},
        ],
    })

    assert discover_qwen_model() == "qwen3:4b"

    mock_get.assert_called_once_with(
        "http://localhost:11434/api/tags",
        timeout=10,
    )


@patch("src.ollama_engine.requests.get")
def test_no_qwen_model(
    mock_get,
    monkeypatch,
):
    monkeypatch.delenv(
        "OLLAMA_MODEL",
        raising=False,
    )

    mock_get.return_value = make_response({
        "models": [
            {"name": "llama3:8b"},
        ],
    })

    with pytest.raises(
        RuntimeError,
        match="No installed Qwen model",
    ):
        discover_qwen_model()


@patch("src.ollama_engine.requests.get")
def test_multiple_qwen_models(
    mock_get,
    monkeypatch,
):
    monkeypatch.delenv(
        "OLLAMA_MODEL",
        raising=False,
    )

    mock_get.return_value = make_response({
        "models": [
            {"name": "qwen3:4b"},
            {"name": "qwen3:8b"},
        ],
    })

    with pytest.raises(
        RuntimeError,
        match="Multiple Qwen models",
    ):
        discover_qwen_model()
