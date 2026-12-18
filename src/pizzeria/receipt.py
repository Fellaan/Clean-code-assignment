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
    receipt_lines = []
    subtotal = 0
    for pizza, size, extras in order:
        price_of_pizza = price(pizza, size)
        price_of_extras = extras_price(size, extras)
        receipt_lines.append(line((size.capitalize() + " " + pizza), price_of_pizza + price_of_extras))
        if len(extras) > 0:
            receipt_lines.append("  + " + ", ".join(extras))
        subtotal += price_of_pizza + price_of_extras
    receipt_lines.append("-" * WIDTH)
    receipt_lines.append(line("Subtotal", subtotal))
    # 10 % off for students
    total = subtotal
    if student and total > 0:
        discount = total * STUDENT_DISCOUNT
        receipt_lines.append(line("Student discount", -discount))
        total -= discount
    if delivery:
        fee = delivery_fee(total)
        receipt_lines.append(line("Delivery", fee))
        total += fee
    receipt_lines.append("=" * WIDTH)
    receipt_lines.append(line("Total", total))
    receipt_lines.append(line("of which VAT", (total - total / (1 + VAT_RATE)))) 
    return "\n".join(receipt_lines)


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