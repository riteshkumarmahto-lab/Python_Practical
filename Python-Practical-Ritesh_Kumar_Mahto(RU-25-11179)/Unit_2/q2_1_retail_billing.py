# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 2
# Question: 2.1 - Modular Retail Inventory & Billing System
import math
import datetime

import billing_utils as bu

inventory = {
    "P101": {"name": "Notebook",      "price": 60.0,   "stock": 100, "category": "Stationery"},
    "P102": {"name": "Gel Pen Pack",  "price": 120.0,  "stock": 50,  "category": "Stationery"},
    "P201": {"name": "USB Cable",     "price": 250.0,  "stock": 30,  "category": "Electronics"},
    "P202": {"name": "Earphones",     "price": 899.0,  "stock": 20,  "category": "Electronics"},
    "P301": {"name": "Basmati Rice 5kg", "price": 640.0, "stock": 25, "category": "Grocery"},
    "P401": {"name": "Water Bottle",  "price": 349.0,  "stock": 40,  "category": "Home"},
}
PROMO_CATEGORIES = {"Electronics", "Home"}
cart = []          # list of (code, qty)


def show_inventory():
    print(f"\n{'Code':<7}{'Item':<20}{'Price':>9}{'Stock':>7}  Category")
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<20}{d['price']:>9.2f}{d['stock']:>7}  {d['category']}")


def add_to_cart():
    code = input("Item code: ").strip().upper()
    if code not in inventory:
        print("  Unknown item code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (stock available: {inventory[code]['stock']}).")
        return
    cart.append((code, qty))
    inventory[code]["stock"] -= qty
    print(f"  Added {qty} x {inventory[code]['name']}.")


def checkout():
    if not cart:
        print("  Cart is empty.")
        return False
    sub, disc, taxable, gst, total = bu.compute_bill(cart, inventory)
    now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    print("\n" + "=" * 48)
    print(f"{'INVOICE':^48}")
    print(f"Date/Time: {now}")
    print("=" * 48)
    print(f"{'Item':<20}{'Qty':>5}{'Price':>11}{'Amount':>12}")
    for code, qty in cart:
        d = inventory[code]
        print(bu.format_line(d["name"], qty, d["price"]))
    print("-" * 48)
    print(f"{'Subtotal':<36}{sub:>12.2f}")
    print(f"{'Discount (' + format(bu.discount_rate(sub) * 100, '.0f') + '%)':<36}{-disc:>12.2f}")
    print(f"{'GST @18%':<36}{gst:>12.2f}")
    print(f"{'GRAND TOTAL (rounded up)':<36}{math.ceil(total):>12.2f}")
    print("=" * 48)
    purchased = bu.unique_categories(cart, inventory)
    rep = bu.promo_report(purchased, PROMO_CATEGORIES)
    print("Categories purchased:", sorted(purchased))
    print("Promo categories matched:", sorted(rep["matched"]))
    print("Promo categories you missed:", sorted(rep["missed_promos"]))
    return True


def main():
    while True:
        print("\n1. Show inventory  2. Add to cart  3. Checkout  4. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_inventory()
        elif ch == "2":
            add_to_cart()
        elif ch == "3":
            if checkout():
                cart.clear()
        elif ch == "4":
            print("Thank you!")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
