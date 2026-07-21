"""
cart.py

Sadrži klasu Cart koja upravlja korpom kupca u online prodavnici.
"""

from product import Product


class Cart:
    """Predstavlja korpu kupca sa proizvodima koje je odabrao."""

    def __init__(self):
        self.cart_items = []  # lista proizvoda u korpi

    def add_to_cart(self, product: Product) -> None:
        """Dodaje proizvod u korpu."""
        self.cart_items.append(product)
        print(f"Proizvod '{product.name}' je dodat u korpu.")

    def calculate_total(self) -> float:
        """Računa ukupnu vrednost korpe, tj. iznos za naplatu."""
        return sum(item.price * item.quantity for item in self.cart_items)

    def display_cart(self) -> None:
        """Prikazuje sadržaj korpe."""
        if not self.cart_items:
            print("Korpa je prazna.")
            return
        print("=== Sadržaj korpe ===")
        for item in self.cart_items:
            item.display_info()
        print(f"Iznos za naplatu: {self.calculate_total():.2f} din")
