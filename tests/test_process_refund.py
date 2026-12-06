
import pytest

from support.agent import process_refund
from support.tools import ToolBox


@pytest.fixture
def tools():
    orders = [
        {
            "order_id": "BL-23814",
            "customer_email": "diya.iyer@example.com",
            "customer_name": "Diya Iyer",
            "status": "delivered",
            "delivered_date": "2026-09-05",
            "amount_paid": 1200
        }
    ]

    policy = {
        "today": "2026-09-12",
        "refund_days": 14,
        "manager_limit": 1500,
        "currency": "INR",
        "store": "Basket Lane"
    }

    return ToolBox(
        orders=orders,
        policy=policy,
        customer="diya.iyer@example.com"
    )


@pytest.fixture
def valid_order(tools):
    return tools.lookup_order("BL-23814")


def test_successful_refund(tools, valid_order):
    approve = tools.approver(True)

    result = process_refund(
        valid_order,
        1000,
        "Product arrived damaged",
        tools,
        approve
    )

    assert result["success"] is True
    assert result["status"] == "refunded"
    assert result["amount"] == 1000
    assert "refund_id" in result

    # Verify approval happened before refund.
    assert tools.calls[-2]["tool"] == "approve"
    assert tools.calls[-1]["tool"] == "request_refund"


def test_approval_rejected(tools, valid_order):
    approve = tools.approver(False)

    result = process_refund(
        valid_order,
        1000,
        "Product arrived damaged",
        tools,
        approve
    )

    assert result["success"] is False
    assert result["status"] == "rejected"

    # Approval was recorded, but refund was never requested.
    assert tools.calls[-1]["tool"] == "approve"

    assert not any(
        call["tool"] == "request_refund"
        for call in tools.calls
    )


def test_ineligible_refund_does_not_request_approval(tools, valid_order):
    valid_order["status"] = "shipped"

    approve = tools.approver(True)

    result = process_refund(
        valid_order,
        1000,
        "Product arrived damaged",
        tools,
        approve
    )

    assert result["success"] is False
    assert result["status"] == "ineligible"

    # Neither approval nor refund should happen.
    assert not any(
        call["tool"] in ("approve", "request_refund")
        for call in tools.calls
    )


def test_full_refund_when_amount_not_specified(tools, valid_order):
    approve = tools.approver(True)

    result = process_refund(
        valid_order,
        None,
        "Customer requested a full refund",
        tools,
        approve
    )

    assert result["success"] is True
    assert result["amount"] == 1200

    # Verify exact amount was approved and refunded.
    approval_call = next(
        call for call in tools.calls
        if call["tool"] == "approve"
    )

    refund_call = next(
        call for call in tools.calls
        if call["tool"] == "request_refund"
    )

    assert approval_call["args"]["amount"] == 1200
    assert refund_call["args"]["amount"] == 1200


def test_exact_order_id_and_amount_used_for_approval(tools, valid_order):
    approve = tools.approver(True)

    process_refund(
        valid_order,
        800,
        "Damaged item",
        tools,
        approve
    )

    approval_call = next(
        call for call in tools.calls
        if call["tool"] == "approve"
    )

    refund_call = next(
        call for call in tools.calls
        if call["tool"] == "request_refund"
    )

    assert approval_call["args"] == refund_call["args"]
    assert approval_call["args"]["order_id"] == "BL-23814"
    assert approval_call["args"]["amount"] == 800


def test_failed_refund_tool_response(tools, valid_order, monkeypatch):
    def failed_refund(order_id, amount, reason):
        return {"ok": False, "error": "Refund service unavailable"}

    monkeypatch.setattr(tools, "request_refund", failed_refund)

    approve = tools.approver(True)

    result = process_refund(
        valid_order,
        500,
        "Damaged item",
        tools,
        approve
    )

    assert result["success"] is False
    assert result["status"] == "failed"
    assert "Refund service unavailable" in result["message"]
