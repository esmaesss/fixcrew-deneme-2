"""Prices are whole cents, so sums have no rounding errors."""


class Cart:
    def __init__(self):
        self.items = {}

    def add(self, product_id: int, price: int, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        old_price, old_quantity = self.items.get(product_id, (price, 0))
        self.items[product_id] = (price, old_quantity + quantity)

    def item_count(self) -> int:
        """Return how many pieces are in the cart."""
        return sum(quantity for _, quantity in self.items.values())

    def is_empty(self) -> bool:
        """Return whether nothing is in the cart."""
        return not self.items

    def product_count(self) -> int:
        """Return how many different products are in the cart."""
        return len(self.items)

    def getSum(self, discount: float = 0.0, *, shipping: int = 600) -> int:
        """Return the total in cents. Shipping is free from 100.00 upwards."""
        total = sum(price * quantity for price, quantity in self.items.values())
        total = int(total * (1 - discount))
        if total >= 10_000:
            shipping = 0
        return total + shipping
