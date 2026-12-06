
import pytest
from support.agent import validate_intent


def valid_response():
    return {
        "intent": "refund",
        "order_id": "BL105",
        "amount": 1200,
        "reason": "Product arrived damaged",
        "requires_human": False,
        "risk_indicators": [],
        "confidence": 0.98
    }


def test_valid_response():
    result = validate_intent(valid_response())
    assert result["intent"] == "refund"


def test_invalid_intent():
    data = valid_response()
    data["intent"] = "delete_order"

    with pytest.raises(ValueError):
        validate_intent(data)


def test_invalid_amount():
    data = valid_response()
    data["amount"] = "1200"

    with pytest.raises(ValueError):
        validate_intent(data)


def test_negative_amount():
    data = valid_response()
    data["amount"] = -100

    with pytest.raises(ValueError):
        validate_intent(data)


def test_invalid_handoff_flag():
    data = valid_response()
    data["requires_human"] = "false"

    with pytest.raises(ValueError):
        validate_intent(data)


def test_missing_field():
    data = valid_response()
    del data["reason"]

    with pytest.raises(ValueError):
        validate_intent(data)


def test_boolean_amount_rejected():
    data = valid_response()
    data["amount"] = True

    with pytest.raises(ValueError):
        validate_intent(data)
