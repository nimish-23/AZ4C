
from support.agent import extract_intent


def test_track_order():
    conversation = [
        {
            "role": "user",
            "content": "Where is my order BL102?"
        }
    ]

    result = extract_intent(conversation)

    print("\nExtracted:", result)

    assert result["intent"] == "track_order"
    assert result["order_id"] == "BL102"


def test_refund():
    conversation = [
        {
            "role": "user",
            "content": "I want a refund of Rs. 1200 for BL105. It arrived damaged."
        }
    ]

    result = extract_intent(conversation)

    print("\nExtracted:", result)

    assert result["intent"] == "refund"
    assert result["order_id"] == "BL105"
    assert result["amount"] == 1200


if __name__ == "__main__":
    test_track_order()
    test_refund()
    print("\nIntent extraction tests passed!")

