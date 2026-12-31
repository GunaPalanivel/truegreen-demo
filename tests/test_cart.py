"""Unit tests for the demo shopping-cart pricing module.

MIT License
Copyright (c) 2026 Guna Palanivel
"""

from __future__ import annotations

from pathlib import Path
import sys

import pytest

DEMO_ROOT = Path(__file__).resolve().parent.parent
if str(DEMO_ROOT) not in sys.path:
    sys.path.insert(0, str(DEMO_ROOT))

from cart import CartItem, apply_discount, calc_total


def test_empty_cart() -> None:
    assert calc_total([]) == 0
    assert calc_total([], discount_percent=10) == 0


def test_multiple_items_without_discount() -> None:
    items = [
        CartItem(sku="book", unit_price=1200, quantity=2),
        CartItem(sku="pen", unit_price=300, quantity=1),
    ]
    assert calc_total(items) == 2700


def test_discount() -> None:
    assert apply_discount(100, 10) == 90
    assert calc_total([CartItem(sku="book", unit_price=100)], discount_percent=10) == 90


def test_zero_and_full_discount() -> None:
    items = [CartItem(sku="mug", unit_price=250, quantity=1)]
    assert calc_total(items, discount_percent=0) == 250
    assert calc_total(items, discount_percent=100) == 0


def test_negative_item_values_rejected() -> None:
    with pytest.raises(ValueError, match="unit_price"):
        CartItem(sku="bad-price", unit_price=-1).line_total()
    with pytest.raises(ValueError, match="quantity"):
        CartItem(sku="bad-qty", unit_price=100, quantity=-2).line_total()


def test_rejects_out_of_range_discount() -> None:
    with pytest.raises(ValueError, match="percent"):
        apply_discount(100, 120)
    with pytest.raises(ValueError, match="percent"):
        apply_discount(100, -5)


def test_hundred_percent_boundary() -> None:
    assert apply_discount(100, 100) == 0


def test_discount_rounds_once_per_cart() -> None:
    items = [CartItem(sku="notebook", unit_price=41, quantity=3)]
    assert calc_total(items, discount_percent=10) == 111
