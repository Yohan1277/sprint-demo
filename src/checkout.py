"""Модуль оформления заказа."""

from typing import Dict, List
import uuid

_orders: List[Dict] = []


def create_order(cart: List[Dict], address: str) -> Dict:
    """Создаёт заказ на основе корзины."""
    if not cart:
        raise ValueError("Корзина пуста")

    if not address.strip():
        raise ValueError("Адрес доставки обязателен")

    order = {
        "id": str(uuid.uuid4())[:8],
        "items": list(cart),
        "address": address,
        "total": sum(
            item["product"]["price"] * item["quantity"]
            for item in cart
        ),
    }

    _orders.append(order)
    return order


def get_orders() -> List[Dict]:
    """Возвращает список созданных заказов."""
    return _orders


def clear_orders() -> None:
    """Очищает список заказов."""
    _orders.clear()