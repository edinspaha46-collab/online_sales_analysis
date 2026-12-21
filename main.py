import random

from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()
manager.add_product(Product("Laptop", 1200.00, 5))
manager.add_product(Product("Mouse", 25.50, 40))
manager.add_product(Product("Keyboard", 45.00, 20))
manager.add_product(Product("Monitor", 300.00, 8))

print("Available products:")
manager.display_products()
print(f"Total inventory value: {manager.total_inventory_value():.2f}")

cart = Cart()
for product in random.sample(manager.products, 3):
    cart.add_to_cart(product)

print()
cart.display_cart()
print(f"Total to pay: {cart.calculate_total():.2f}")