# Online Sales Analysis

A simple Python project for managing products and a customer shopping cart in an online store, built with object-oriented programming and versioned with Git.

## Classes

### Product (product.py)
Represents a single product.
- Attributes: name, price, quantity
- display_info() - prints product details
- update_quantity(new_quantity) - updates the product quantity

### ProductManager (product_manager.py)
Manages the list of all available products.
- Attribute: products - list of products
- add_product(product) - adds a product
- display_products() - prints all products
- total_inventory_value() - returns the total value of all products (price x quantity)
- remove_product(name) - removes a product by name

### Cart (cart.py)
Manages a customer's shopping cart.
- Attribute: cart_items - list of products in the cart
- add_to_cart(product) - adds a product to the cart
- calculate_total() - returns the total amount to pay
- display_cart() - prints the cart contents

## How to run

Run `python main.py` in the project folder. The script creates products, adds three random products to the cart and prints the cart contents and the total to pay.

## Security

config.json (API keys and other sensitive data), screenshots and Python cache files are excluded from version control via .gitignore.