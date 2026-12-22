"""Тесты модуля истории заказов."""
import pytest

from src.orders import find_order, filter_orders_by_min_total


@pytest.fixture
def sample_orders():
    return [
        {"id": "a1b2c3d4", "total": 75000},
        {"id": "e5f6g7h8", "total": 1500},
        {"id": "i9j0k1l2", "total": 12000},
    ]


def test_find_order_success(sample_orders):
    order = find_order(sample_orders, "a1b2c3d4")

    assert order is not None
    assert order["total"] == 75000


def test_find_order_not_found(sample_orders):
    order = find_order(sample_orders, "unknown")

    assert order is None


def test_filter_orders_by_min_total(sample_orders):
    result = filter_orders_by_min_total(sample_orders, 10000)

    assert len(result) == 2
    assert all(order["total"] >= 10000 for order in result)


def test_filter_orders_returns_empty_list(sample_orders):
    result = filter_orders_by_min_total(sample_orders, 100000)

    assert result == []


def test_filter_orders_includes_exact_minimum(sample_orders):
    result = filter_orders_by_min_total(sample_orders, 12000)

    assert len(result) == 2