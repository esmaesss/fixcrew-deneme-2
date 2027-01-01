from shop.cart import Cart


def test_default_shipping_is_6_00():
    cart = Cart()
    cart.add(1, 1_000, 1)  # 10,00 TL
    assert cart.getSum() == 1_600  # 10,00 + 6,00 kargo


def test_free_shipping_from_100_00():
    cart = Cart()
    cart.add(1, 10_000, 1)  # Tam 100,00 TL
    assert cart.getSum() == 10_000  # Kargo ücretsiz


def test_shipping_applies_just_below_free_shipping_limit():
    cart = Cart()
    cart.add(1, 9_999, 1)  # 99,99 TL
    assert cart.getSum() == 10_599  # 99,99 + 6,00 kargo
