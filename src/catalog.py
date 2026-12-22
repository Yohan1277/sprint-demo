"""Модуль каталога товаров."""

from typing import Dict, List

_products: List[Dict] = [
    {"id": 1, "name": "Ноутбук", "price": 75000},
    {"id": 2, "name": "Мышь", "price": 1500},
    {"id": 3, "name": "Клавиатура", "price": 3500},
]


def list_products() -> List[Dict]:
    """Возвращает список всех товаров."""
    return _products


def get_product(product_id: int) -> Dict:
    """Возвращает товар по его идентификатору."""
    for product in _products:
        if product["id"] == product_id:
            return product

    raise KeyError(f"Товар с id={product_id} не найден")