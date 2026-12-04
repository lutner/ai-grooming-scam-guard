"""Tests for versioned prompt integration with Ollama."""

import json
from unittest.mock import Mock, patch

import pytest

from src.ollama_engine import (
    SYSTEM_PROMPT,
    ollama_classify,
)

from src.prompt_manager import load_prompt


pytestmark = pytest.mark.contract


VALID_PREDICTION = {
    "flagged": False,
    "risk_category": "none",
    "reason": "Synthetic benign message",
}


def make_response():
    response = Mock()

    response.json.return_value = {
        "response": json.dumps(VALID_PREDICTION),
    }

    return response


@pytest.mark.parametrize("version", ["v1", "v2", "v3"])
@patch("src.ollama_engine.requests.post")
def test_selected_prompt_sent_to_api(mock_post, version):
    mock_post.return_value = make_response()

    ollama_classify(
        "Synthetic test",
        "qwen3:4b",
        prompt_version=version,
    )

    payload = mock_post.call_args.kwargs["json"]

    assert payload["system"] == load_prompt(version)


@patch("src.ollama_engine.requests.post")
def test_default_prompt_is_v1(mock_post):
    mock_post.return_value = make_response()

    ollama_classify("Test", "qwen3:4b")

    payload = mock_post.call_args.kwargs["json"]

    assert payload["system"] == SYSTEM_PROMPT


@patch("src.ollama_engine.requests.post")
def test_invalid_prompt_prevents_api_call(mock_post):
    with pytest.raises(ValueError):
        ollama_classify(
            "Test",
            "qwen3:4b",
            prompt_version="invalid",
        )

    mock_post.assert_not_called()


@patch("src.ollama_engine.requests.post")
def test_prompt_version_preserves_response_contract(mock_post):
    mock_post.return_value = make_response()

    result = ollama_classify(
        "Test",
        "qwen3:4b",
        prompt_version="v2",
    )

    assert result == VALID_PREDICTION