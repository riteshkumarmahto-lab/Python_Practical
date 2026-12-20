# Name: YOUR_NAME
# Roll Number: YOUR_ROLL_NO
# Unit: 2
# Question: 2.1 - helper module (billing_utils.py)

GST_RATE = 0.18


def discount_rate(subtotal):
    """Tiered discount based on cart subtotal."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def compute_bill(cart, inventory):
    """Return (subtotal, discount, taxable, gst, total) for the cart list."""
    subtotal = sum(inventory[code]["price"] * qty for code, qty in cart)
    discount = subtotal * discount_rate(subtotal)
    taxable = subtotal - discount
    gst = taxable * GST_RATE
    return subtotal, discount, taxable, gst, taxable + gst


def unique_categories(cart, inventory):
    """Set of unique categories purchased."""
    return {inventory[code]["category"] for code, _ in cart}


def promo_report(purchased, promo):
    """Set operations comparing purchased categories and promotional ones."""
    return {
        "matched": purchased & promo,
        "missed_promos": promo - purchased,
        "non_promo": purchased - promo,
        "all_seen": purchased | promo,
    }


def format_line(name, qty, price):
    return f"{name:<20}{qty:>5}{price:>11.2f}{qty * price:>12.2f}"
