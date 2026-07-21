"""
product.py

Sadrži klasu Product koja predstavlja jedan proizvod u sistemu
za upravljanje online prodajom.
"""


class Product:
    """Predstavlja pojedinačni proizvod sa nazivom, cenom i količinom."""

    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self) -> None:
        """Prikazuje informacije o proizvodu."""
        print(
            f"Naziv: {self.name} | Cena: {self.price:.2f} din | "
            f"Količina: {self.quantity} | Ukupna vrednost: {self.total_value():.2f} din"
        )

    def update_quantity(self, amount: int) -> None:
        """
        Ažurira količinu proizvoda za zadati iznos (pozitivan za dodavanje,
        negativan za oduzimanje). Količina ne može biti manja od 0.
        """
        new_quantity = self.quantity + amount
        if new_quantity < 0:
            print(f"Greška: Nema dovoljno proizvoda '{self.name}' na stanju.")
            return
        self.quantity = new_quantity

    def total_value(self) -> float:
        """Vraća ukupnu vrednost ovog proizvoda (cena * količina)."""
        return self.price * self.quantity

    def __repr__(self) -> str:
        return f"Product(name={self.name!r}, price={self.price}, quantity={self.quantity})"
