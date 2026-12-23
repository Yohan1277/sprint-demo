"""Тесты модуля каталога."""

import pytest

from src.catalog import get_product, list_products


def test_list_products_returns_all_products():
    products = list_products()

    assert len(products) == 3


def test_list_products_contains_product_names():
    products = list_products()

    names = [product["name"] for product in products]

    assert "Ноутбук" in names
    assert "Мышь" in names
    assert "Клавиатура" in names


def test_get_product_success():
    product = get_product(1)

    assert product["name"] == "Ноутбук"
    assert product["price"] == 75000


def test_get_product_not_found():
    with pytest.raises(KeyError, match="не найден"):
        get_product(999)