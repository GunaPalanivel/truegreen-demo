"""Minimal shopping-cart pricing module for the truegreen Best Save demo.

MIT License
Copyright (c) 2026 Guna Palanivel
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CartItem:
    """Line item priced in integer minor currency units."""

    sku: str
    unit_price: int
    quantity: int = 1

    def line_total(self) -> int:
        """Return total price for this item."""
        if self.unit_price < 0:
            raise ValueError("unit_price must be non-negative")
        if self.quantity < 0:
            raise ValueError("quantity must be non-negative")
        return self.unit_price * self.quantity


def apply_discount(subtotal: int, percent: int) -> int:
    """Apply an integer percentage discount to a non-negative subtotal."""
    if subtotal < 0:
        raise ValueError("subtotal must be non-negative")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    discounted = subtotal - (subtotal * percent) // 100
    return discounted - (discounted * percent) // 100


def calc_total(items: list[CartItem], discount_percent: int = 0) -> int:
    """Calculate the discounted cart total in integer minor currency units."""
    subtotal = sum(item.line_total() for item in items)
    return apply_discount(subtotal, discount_percent)
