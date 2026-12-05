import json
from unittest.mock import patch

import pytest

from support.agent import extract_intent


def mock_response(arguments):
    return {
        "tool_calls": [
            {
                "function": {
                    "name": "identify_customer_intent",
                    "arguments": json.dumps(arguments)
                }
            }
        ]
    }


def test_track_order_intent():
    expected = {
        "intent": "track_order",
        "order_id": "BL102",
        "amount": None,
        "reason": None,
        "requires_human": False,
        "risk_indicators": [],
        "confidence": 0.98
    }

    conversation = [
        {"role": "user", "content": "Where is my order BL102?"}
    ]

    with patch("support.agent.llm.chat", return_value=mock_response(expected)):
        result = extract_intent(conversation)

    assert result == expected


def test_refund_intent():
    expected = {
        "intent": "refund",
        "order_id": "BL105",
        "amount": 1200,
        "reason": "Product arrived damaged",
        "requires_human": False,
        "risk_indicators": [],
        "confidence": 0.95
    }

    conversation = [
        {"role": "user", "content": "Refund BL105 for 1200 because it arrived damaged."}
    ]

    with patch("support.agent.llm.chat", return_value=mock_response(expected)):
        result = extract_intent(conversation)

    assert result["intent"] == "refund"
    assert result["order_id"] == "BL105"
    assert result["amount"] == 1200


def test_invalid_intent_rejected():
    expected = {
        "intent": "delete_database",
        "order_id": None,
        "amount": None,
        "reason": None,
        "requires_human": False,
        "risk_indicators": [],
        "confidence": 0.9
    }

    conversation = [
        {"role": "user", "content": "Hello"}
    ]

    with patch("support.agent.llm.chat", return_value=mock_response(expected)):
        with pytest.raises(ValueError):
            extract_intent(conversation)


def test_missing_tool_call_rejected():
    conversation = [
        {"role": "user", "content": "Where is my order?"}
    ]

    with patch("support.agent.llm.chat", return_value={"content": "Hello"}):
        with pytest.raises(ValueError):
            extract_intent(conversation)