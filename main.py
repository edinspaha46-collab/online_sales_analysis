import random

from product import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()
manager.add_product(Product("Gaming Laptop", 1200.00, 3))
manager.add_product(Product("Wireless Mouse", 25.50, 50))
manager.add_product(Product("Mechanical Keyboard", 45.00, 15))
manager.add_product(Product("4K Monitor", 300.00, 10))

cart = Cart()
for product in random.sample(manager.products, 3):
    cart.add_to_cart(product)

cart.display_cart()
print(f"Total to pay: {cart.calculate_total():.2f}")