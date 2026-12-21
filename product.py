class Product:
    """Represents a single product in the online store."""

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        """Print product details."""
        print(f"{self.name} - price: {self.price:.2f}, quantity: {self.quantity}")

    def update_quantity(self, new_quantity):
        """Set a new quantity for the product."""
        self.quantity = new_quantity