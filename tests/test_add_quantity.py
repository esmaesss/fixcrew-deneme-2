import pytest

from shop.cart import Cart


def test_add_rejects_zero_quantity():
    cart = Cart()
    with pytest.raises(ValueError):
        cart.add(1, 300, 0)


def test_add_rejects_negative_quantity():
    cart = Cart()
    with pytest.raises(ValueError):
        cart.add(1, 300, -1)


def test_add_accepts_positive_quantity():
    cart = Cart()
    cart.add(1, 300, 1)
    assert cart.item_count() == 1
