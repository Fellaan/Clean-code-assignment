"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""

DELIVERY_FEE = 49
FREE_DELIVERY_FROM = 300
PREMIUM_EXTRA = 25
NORMAL_EXTRA = 10
VAT_RATE = 0.12
WIDTH = 36
STUDENT_DISCOUNT = 0.1

MENU = {
    "margherita": 85,
    "vesuvio": 95,
    "funghi": 95,
    "capricciosa": 105,
    "quattro stagioni": 115
}

SIZES = {
    "small": 0.8,
    "family": 2,
    "": 1
}


def receipt(order, student, delivery):
    
    """Return the receipt for an order, as text."""
    
    processed_order = process_order(order, student, delivery)
    return format_receipt(*processed_order)
    

def price(pizza, size):
    """Return the price of a pizza."""
    if pizza not in MENU:
        raise ValueError("No such pizza: " + pizza)
    return MENU[pizza] * SIZES.get(size, 1)

def line(text, amount):
    """Return a line of fthe receipt: the text, then the amount, right-aligned"""
    return text.ljust(28) + f"{amount:8.2f}"

def extras_price(size, extras):
    price_of_extras = 0
    for extra in extras:
        if extra == "prosciutto" or extra == "bufala":
            price_of_extras += PREMIUM_EXTRA
        else:
            price_of_extras += NORMAL_EXTRA
    if size == "family":
        return price_of_extras * 2
    return price_of_extras

def delivery_fee(total):
    if total >= FREE_DELIVERY_FROM:
        return 0
    return DELIVERY_FEE

def process_order(order, student, delivery):
    """Calculates the totals for an order. no text is made here."""
    pizzas = []
    subtotal = 0
    for pizza, size, extras in order:
        amount = price(pizza, size) + extras_price(size, extras)
        pizzas.append((size.capitalize() + " " + pizza, extras, amount))
        subtotal += amount
    total = subtotal
    discount = None
    if student and total > 0:
        discount = total * STUDENT_DISCOUNT
        total -= discount
    fee = None
    if delivery:
        fee = delivery_fee(total)
        total += fee
    vat = total - total / (1 + VAT_RATE)
    return pizzas, subtotal, total, discount, fee, vat

def format_receipt(pizzas, subtotal, total, discount, fee, vat):
    receipt_lines = []
    for pizza, extras, price in pizzas:
        receipt_lines.append(line(pizza, price))
        if len(extras) > 0:
            receipt_lines.append("  + " + ", ".join(extras))    
    receipt_lines.append("-" * WIDTH)
    receipt_lines.append(line("Subtotal", subtotal))
    if discount is not None:
        receipt_lines.append(line("Student discount", -discount))
    if fee is not None:
        receipt_lines.append(line("Delivery", fee))
    receipt_lines.append("=" * WIDTH)
    receipt_lines.append(line("Total", total))
    receipt_lines.append(line("of which VAT", vat))
    return "\n".join(receipt_lines)