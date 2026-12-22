"""Тесты модуля оформления заказа."""

import pytest

from src.checkout import create_order, get_orders, clear_orders


@pytest.fixture(autouse=True)
def clean_orders():
    clear_orders()
    yield
    clear_orders()


def test_create_order_success():
    cart = [
        {
            "product": {"id": 1, "name": "Ноутбук", "price": 75000},
            "quantity": 1,
        }
    ]

    order = create_order(cart, "Москва, ул. Ленина, 10")

    assert order["address"] == "Москва, ул. Ленина, 10"
    assert order["total"] == 75000
    assert len(order["id"]) == 8


def test_create_order_empty_cart():
    with pytest.raises(ValueError, match="Корзина пуста"):
        create_order([], "Москва, ул. Ленина, 10")


def test_create_order_empty_address():
    cart = [
        {
            "product": {"id": 1, "name": "Ноутбук", "price": 75000},
            "quantity": 1,
        }
    ]

    with pytest.raises(ValueError, match="Адрес доставки"):
        create_order(cart, "   ")


def test_created_order_is_saved():
    cart = [
        {
            "product": {"id": 2, "name": "Мышь", "price": 1500},
            "quantity": 2,
        }
    ]

    order = create_order(cart, "Москва, ул. Мира, 5")

    assert order in get_orders()
    assert len(get_orders()) == 1


def test_multiple_orders_have_different_ids():
    cart = [
        {
            "product": {"id": 1, "name": "Ноутбук", "price": 75000},
            "quantity": 1,
        }
    ]

    first_order = create_order(cart, "Москва, ул. Ленина, 10")
    second_order = create_order(cart, "Москва, ул. Мира, 5")

    assert first_order["id"] != second_order["id"]