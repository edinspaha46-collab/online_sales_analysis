class ProductManager:
    """Manages the list of all available products."""

    def __init__(self):
        self.products = []

    def add_product(self, product):
        """Add a product to the list."""
        self.products.append(product)

    def display_products(self):
        """Print all products."""
        for product in self.products:
            product.display_info()

    def total_inventory_value(self):
        """Return the total value of all products (price x quantity)."""
        return sum(product.price * product.quantity for product in self.products)

    def remove_product(self, name):
        """Remove a product by name. Return True if it was removed."""
        for product in self.products:
            if product.name == name:
                self.products.remove(product)
                return True
        return False