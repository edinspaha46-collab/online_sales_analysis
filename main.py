from product import Product
from product_manager import ProductManager

manager = ProductManager()
manager.add_product(Product("Gaming Laptop", 1200.00, 3))
manager.add_product(Product("Wireless Mouse", 25.50, 50))
manager.add_product(Product("Mechanical Keyboard", 45.00, 15))
manager.add_product(Product("4K Monitor", 300.00, 10))