# test_shopping_service.py - ST-1 (STU-203)
import pytest
from services import CourseService
from shopping_service import ShoppingService
from strategies import (
    DefaultStrategy,
    FixedDiscountStrategy,
    PercentageDiscountStrategy,
)

MOCK_DB_FOR_TESTS = {
    "cs": [
        {"id": "101", "name": "Intro", "prereqs": [], "price": 100},
        {"id": "202", "name": "Data Structures", "prereqs": ["101"], "price": 150},
    ],
    "math": [
        {"id": "901", "name": "Calculus", "prereqs": [], "price": 120},
    ],
}


@pytest.fixture
def cart():
    """עגלה ריקה חדשה, עם CourseService מוזרק שמשתמש ב-DB המזויף"""
    return ShoppingService(CourseService(db=MOCK_DB_FOR_TESTS))


def cart_ids(cart):
    return [course["id"] for course in cart.get_items()]


# --- הוספה לעגלה ---

def test_add_existing_course_to_empty_cart(cart):
    assert cart.add_to_cart("101") is True
    assert cart_ids(cart) == ["101"]


def test_add_same_course_twice_does_not_duplicate(cart):
    cart.add_to_cart("101")

    assert cart.add_to_cart("101") is False
    assert cart_ids(cart) == ["101"]


def test_add_unknown_course_raises_and_cart_unchanged(cart):
    cart.add_to_cart("101")

    with pytest.raises(ValueError):
        cart.add_to_cart("999")

    assert cart_ids(cart) == ["101"]


def test_get_items_returns_a_copy(cart):
    cart.add_to_cart("101")

    cart.get_items().clear()

    assert cart_ids(cart) == ["101"]


# --- חישוב סכום ---

def test_calculate_total_uses_a_different_strategy_per_course(cart):
    strategies = {
        "101": PercentageDiscountStrategy(10),  # 100 -> 90
        "202": DefaultStrategy(),               # 150 -> 150
        "901": FixedDiscountStrategy(20),       # 120 -> 100
    }
    for course_id in strategies:
        cart.add_to_cart(course_id)

    total = cart.calculate_total(lambda course: strategies[course["id"]])

    assert total == pytest.approx(340)


def test_calculate_total_of_empty_cart_is_zero(cart):
    assert cart.calculate_total(lambda course: DefaultStrategy()) == 0
