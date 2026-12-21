from product import Product
from product_manager import ProductManager

manager = ProductManager()
manager.add_product(Product("Laptop", 1200.00, 5))
manager.add_product(Product("Mouse", 25.50, 40))
manager.add_product(Product("Keyboard", 45.00, 20))
manager.add_product(Product("Monitor", 300.00, 8))

print("Available products:")
manager.display_products()
print(f"Total inventory value: {manager.total_inventory_value():.2f}")