from shop.cart import Cart


def test_new_cart_has_no_products():
    assert Cart().product_count() == 0


def test_the_same_product_counts_once():
    cart = Cart()
    cart.add(1, 300, 2)
    cart.add(1, 300)
    cart.add(2, 900)
    assert cart.product_count() == 2
