"""
product_manager.py

Sadrži klasu ProductManager koja upravlja kolekcijom proizvoda
(dodavanje, prikaz i obračun ukupne vrednosti).
"""

from product import Product


class ProductManager:
    """Upravlja listom svih dostupnih proizvoda u sistemu."""

    def __init__(self):
        self.products = []  # lista svih dostupnih proizvoda

    def add_product(self, product: Product) -> None:
        """Dodaje novi proizvod u listu dostupnih proizvoda."""
        self.products.append(product)
        print(f"Proizvod '{product.name}' je uspešno dodat.")

    def remove_product(self, name: str) -> None:
        """Uklanja proizvod iz liste dostupnih proizvoda prema imenu."""
        for product in self.products:
            if product.name == name:
                self.products.remove(product)
                print(f"Proizvod '{name}' je uspešno uklonjen.")
                return
        print(f"Proizvod '{name}' nije pronađen u listi proizvoda.")

    def display_all_products(self) -> None:
        """Prikazuje sve proizvode u sistemu."""
        if not self.products:
            print("Trenutno nema dostupnih proizvoda.")
            return
        print("=== Lista svih proizvoda ===")
        for product in self.products:
            product.display_info()

    def display_total_value(self) -> None:
        """Prikazuje ukupnu vrednost svih proizvoda u inventaru."""
        total = sum(product.total_value() for product in self.products)
        print(f"Ukupna vrednost inventara: {total:.2f} din")
