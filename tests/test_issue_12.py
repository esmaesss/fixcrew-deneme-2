from shop.cart import Cart


def test_default_shipping_is_5_00():
    cart = Cart()
    cart.add(1, 1_000, 1)  # 10,00 TL
    assert cart.getSum() == 1_500  # 10,00 + 5,00 kargo
