from shop.cart import Cart


def test_new_cart_is_empty():
    assert Cart().is_empty()


def test_cart_with_a_product_is_not_empty():
    cart = Cart()
    cart.add(1, 300)
    assert not cart.is_empty()
