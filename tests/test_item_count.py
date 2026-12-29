from shop.cart import Cart


def test_empty_cart_has_no_items():
    assert Cart().item_count() == 0


def test_pieces_of_all_products_are_counted():
    cart = Cart()
    cart.add(1, 300, 2)
    cart.add(2, 900)
    cart.add(1, 300)
    assert cart.item_count() == 4
