import pytest

from shop.cart import Cart


def test_free_shipping_at_exactly_100():
    cart = Cart()
    cart.add(1, 10_000, 1)  # Toplam tam 100,00 TL (10_000 kuruş)
    assert cart.getSum() == 10_000  # Kargo ücretsiz olmalı, 10_500 değil
