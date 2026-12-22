"""Модуль корзины."""

from typing import Dict, List

_cart: List[Dict] = []


def add_to_cart(product: Dict, quantity: int = 1) -> None:
    """Добавляет товар в корзину."""
    if quantity <= 0:
        raise ValueError("Количество должно быть положительным")

    for item in _cart:
        if item["product"]["id"] == product["id"]:
            item["quantity"] += quantity
            return

    _cart.append({"product": product, "quantity": quantity})


def get_cart() -> List[Dict]:
    """Возвращает содержимое корзины."""
    return _cart


def clear_cart() -> None:
    """Очищает корзину."""
    _cart.clear()


def total_price() -> float:
    """Вычисляет общую стоимость товаров в корзине."""
    return sum(
        item["product"]["price"] * item["quantity"]
        for item in _cart
    )