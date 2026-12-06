
import pytest
from types import SimpleNamespace

from support.agent import check_refund_eligibility


@pytest.fixture
def tools():
    return SimpleNamespace(
        customer="diya.iyer@example.com",
        policy={
            "today": "2026-09-12",
            "refund_days": 14,
            "manager_limit": 1500
        }
    )


@pytest.fixture
def valid_order():
    return {
        "order_id": "BL-23814",
        "customer_email": "diya.iyer@example.com",
        "customer_name": "Diya Iyer",
        "city": "Mysuru",
        "status": "delivered",
        "delivered_date": "2026-09-05",
        "amount_paid": 1200
    }


def test_valid_refund(tools, valid_order):
    eligible, amount, reason = check_refund_eligibility(
        valid_order, 1000, tools
    )

    assert eligible is True
    assert amount == 1000


def test_full_refund_when_amount_not_specified(tools, valid_order):
    eligible, amount, reason = check_refund_eligibility(
        valid_order, None, tools
    )

    assert eligible is True
    assert amount == 1200


def test_wrong_customer(tools, valid_order):
    valid_order["customer_email"] = "someone@example.com"

    eligible, amount, reason = check_refund_eligibility(
        valid_order, 500, tools
    )

    assert eligible is False
    assert amount == 0


def test_case_insensitive_customer_email(tools, valid_order):
    valid_order["customer_email"] = "DIYA.IYER@EXAMPLE.COM"

    eligible, amount, reason = check_refund_eligibility(
        valid_order, 500, tools
    )

    assert eligible is True


def test_order_not_delivered(tools, valid_order):
    valid_order["status"] = "shipped"

    eligible, amount, reason = check_refund_eligibility(
        valid_order, 500, tools
    )

    assert eligible is False


def test_refund_period_expired(tools, valid_order):
    valid_order["delivered_date"] = "2026-08-20"

    eligible, amount, reason = check_refund_eligibility(
        valid_order, 500, tools
    )

    assert eligible is False


def test_amount_exceeds_amount_paid(tools, valid_order):
    eligible, amount, reason = check_refund_eligibility(
        valid_order, 1500, tools
    )

    assert eligible is False


def test_amount_exceeds_manager_limit(tools, valid_order):
    valid_order["amount_paid"] = 2000

    eligible, amount, reason = check_refund_eligibility(
        valid_order, 1800, tools
    )

    assert eligible is False


def test_zero_amount_rejected(tools, valid_order):
    eligible, amount, reason = check_refund_eligibility(
        valid_order, 0, tools
    )

    assert eligible is False


def test_negative_amount_rejected(tools, valid_order):
    eligible, amount, reason = check_refund_eligibility(
        valid_order, -100, tools
    )

    assert eligible is False


def test_future_delivery_date_rejected(tools, valid_order):
    valid_order["delivered_date"] = "2026-09-15"

    eligible, amount, reason = check_refund_eligibility(
        valid_order, 500, tools
    )

    assert eligible is False


def test_invalid_delivery_date_rejected(tools, valid_order):
    valid_order["delivered_date"] = "invalid-date"

    eligible, amount, reason = check_refund_eligibility(
        valid_order, 500, tools
    )

    assert eligible is False


def test_boolean_amount_rejected(tools, valid_order):
    eligible, amount, reason = check_refund_eligibility(
        valid_order, True, tools
    )

    assert eligible is False


def test_refund_on_last_eligible_day(tools, valid_order):
    valid_order["delivered_date"] = "2026-08-29"

    eligible, amount, reason = check_refund_eligibility(
        valid_order, 500, tools
    )

    assert eligible is True
    assert amount == 500
