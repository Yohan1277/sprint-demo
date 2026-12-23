"""Тесты модуля корзины."""

import pytest

from src.cart import add_to_cart, get_cart, clear_cart, total_price


@pytest.fixture(autouse=True)
def clean_cart():
    clear_cart()
    yield
    clear_cart()


def test_add_product_to_cart():
    product = {"id": 1, "name": "Ноутбук", "price": 75000}

    add_to_cart(product)

    assert len(get_cart()) == 1
    assert get_cart()[0]["quantity"] == 1


def test_add_same_product_increases_quantity():
    product = {"id": 1, "name": "Ноутбук", "price": 75000}

    add_to_cart(product, 1)
    add_to_cart(product, 2)

    assert len(get_cart()) == 1
    assert get_cart()[0]["quantity"] == 3


def test_add_product_with_invalid_quantity():
    product = {"id": 1, "name": "Ноутбук", "price": 75000}

    with pytest.raises(ValueError, match="положительным"):
        add_to_cart(product, 0)


def test_total_price():
    laptop = {"id": 1, "name": "Ноутбук", "price": 75000}
    mouse = {"id": 2, "name": "Мышь", "price": 1500}

    add_to_cart(laptop, 1)
    add_to_cart(mouse, 2)

    assert total_price() == 78000


def test_clear_cart():
    product = {"id": 1, "name": "Ноутбук", "price": 75000}

    add_to_cart(product)
    clear_cart()

    assert get_cart() == []
    assert total_price() == 0