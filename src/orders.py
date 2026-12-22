"""Модуль истории заказов."""

from typing import List, Dict, Optional


def find_order(orders: List[Dict], order_id: str) -> Optional[Dict]:
    """Находит заказ по идентификатору."""
    for order in orders:
        if order["id"] == order_id:
            return order

    return None


def filter_orders_by_min_total(
    orders: List[Dict],
    min_total: float
) -> List[Dict]:
    """Возвращает заказы с суммой не меньше указанной."""
    return [
        order for order in orders
        if order["total"] >= min_total
    ]