
from datetime import date

from shopassist.database import (
    PRODUCTS,
    ORDERS,
    search_products,
    check_inventory,
    track_order,
    check_return_eligibility
)

# ==========================================
# PRODUCT TESTS
# ==========================================

def test_product_search():

    result = search_products("Nike")

    assert "Nike Air Max" in result

def test_product_not_found():

    result = search_products("Unknown Product")

    assert result == "No matching products found."

# ==========================================
# INVENTORY TESTS
# ==========================================

def test_available_inventory():

    result = check_inventory("Nike Air Max", "8")

    assert '"available": true' in result

def test_zero_inventory():

    result = check_inventory("Nike Air Max", "9")

    assert '"available": false' in result

def test_invalid_size():

    result = check_inventory("Nike Air Max", "12")

    assert '"available": false' in result

# ==========================================
# ORDER TESTS
# ==========================================

def test_order_verification_success():

    result = track_order(
        "1001",
        "customer@example.com"
    )

    assert "TRK123456" in result

def test_order_verification_failure():

    result = track_order(
        "1001",
        "wrong@example.com"
    )

    assert "verification failed" in result.lower()

def test_invalid_order():

    result = track_order(
        "9999",
        "customer@example.com"
    )

    assert result == "Order not found."

# ==========================================
# RETURN TESTS
# ==========================================

def test_return_eligibility():

    original_date = ORDERS["1003"]["delivered_at"]

    try:
        ORDERS["1003"]["delivered_at"] = date.today().isoformat()

        result = check_return_eligibility(
            "1003",
            "sara@example.com",
            True
        )

        assert '"eligible": true' in result

    finally:
        ORDERS["1003"]["delivered_at"] = original_date

def test_return_wrong_email():

    result = check_return_eligibility(
        "1003",
        "wrong@example.com",
        True
    )

    assert "verification failed" in result.lower()

def test_return_undelivered_order():

    result = check_return_eligibility(
        "1001",
        "customer@example.com",
        True
    )

    assert "only available after delivery" in result.lower()

def test_return_used_product():

    result = check_return_eligibility(
        "1003",
        "sara@example.com",
        False
    )

    assert "condition" in result.lower()