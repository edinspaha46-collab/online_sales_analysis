class Cart:
    """Represents a customer's shopping cart."""

    def __init__(self):
        self.cart_items = []

    def add_to_cart(self, product):
        """Add a product to the cart."""
        self.cart_items.append(product)

    def calculate_total(self):
        """Return the total amount to pay."""
        return sum(item.price for item in self.cart_items)

    def display_cart(self):
        """Print all products in the cart."""
        print("Cart contents:")
        for item in self.cart_items:
            print(f"- {item.name}: {item.price:.2f}")