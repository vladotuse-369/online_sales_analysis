"""
main.py

Glavni ulazni fajl za demonstraciju rada sistema za online prodaju.
"""

import random

from product import Product
from product_manager import ProductManager
from cart import Cart


def main():
    manager = ProductManager()

    # Dodavanje nekoliko proizvoljnih proizvoda (izmenjena imena i količine)
    manager.add_product(Product("Gejmerski laptop", 1099.99, 8))
    manager.add_product(Product("Bežični miš Pro", 24.99, 60))
    manager.add_product(Product("Mehanička tastatura RGB", 79.99, 20))
    manager.add_product(Product("Monitor 27\"", 189.99, 12))
    manager.add_product(Product("USB-C Hub", 15.50, 35))

    print()
    # Kreiranje korpe i dodavanje tri nasumično odabrana proizvoda
    cart = Cart()
    random_products = random.sample(manager.products, 3)
    for product in random_products:
        cart.add_to_cart(product)

    print()
    cart.display_cart()


if __name__ == "__main__":
    main()
