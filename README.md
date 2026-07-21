# Online Sales Analysis

Jednostavan Python projekat za upravljanje proizvodima, inventarom i korpom
kupca u okviru online prodavnice. Projekat je razvijen kao vežba iz
verzionisanja koda pomoću Git-a (grananje, spajanje, rešavanje konflikata,
`.gitignore`).

## Struktura projekta

```
online_sales_analysis/
├── product.py           # Klasa Product
├── product_manager.py   # Klasa ProductManager
├── cart.py               # Klasa Cart
├── main.py               # Glavni ulazni fajl / demonstracija
├── .gitignore
└── README.md
```

## Klase i funkcionalnosti

### `Product` (product.py)
Predstavlja jedan proizvod.
- **Atributi:** `name`, `price`, `quantity`
- **Metodi:**
  - `display_info()` – prikazuje informacije o proizvodu (naziv, cena,
    količina, ukupna vrednost)
  - `update_quantity(amount)` – ažurira količinu proizvoda za zadati iznos
  - `total_value()` – vraća ukupnu vrednost proizvoda (cena × količina)

### `ProductManager` (product_manager.py)
Upravlja kolekcijom svih dostupnih proizvoda.
- **Atribut:** `products` – lista svih dostupnih proizvoda
- **Metodi:**
  - `add_product(product)` – dodaje proizvod u listu
  - `remove_product(name)` – uklanja proizvod iz liste prema imenu
  - `display_all_products()` – prikazuje sve proizvode
  - `display_total_value()` – prikazuje ukupnu vrednost svih proizvoda u
    inventaru

### `Cart` (cart.py)
Upravlja korpom kupca.
- **Atribut:** `cart_items` – lista proizvoda u korpi
- **Metodi:**
  - `add_to_cart(product)` – dodaje proizvod u korpu
  - `calculate_total()` – računa ukupnu vrednost korpe (iznos za naplatu)
  - `display_cart()` – prikazuje sadržaj korpe i iznos za naplatu

## Pokretanje

```bash
python3 main.py
```

`main.py` kreira instancu `ProductManager`-a, dodaje nekoliko proizvoda,
kreira `Cart` i dodaje u nju tri nasumično odabrana proizvoda iz liste
dostupnih proizvoda, a zatim ispisuje sadržaj korpe i ukupan iznos za
naplatu.

## Istorija razvoja (Git grane)

- `main` – glavna grana
- `add-product-removal` – dodata funkcionalnost uklanjanja proizvoda
  (spojena u `main`)
- `add-cart-functionality` – dodata klasa `Cart` i njena demonstracija u
  `main.py` (spojena u `main`)

## Napomena o poverljivim podacima

Fajl `config.json` (sadrži API ključ i URL baze podataka) i svi snimci
ekrana (`screenshots/`, `*.png`, `*.jpg`) su namerno izuzeti iz
verzionisanja putem `.gitignore` fajla.
