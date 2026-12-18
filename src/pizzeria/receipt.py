"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""

DELIVERY_FEE = 49
FREE_DELIVERY_FROM = 300
PREMIUM_EXTRA = 25
NORMAL_EXTRA = 10
VAT_RATE = 0.12
WIDTH = 36


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt_lines = []
    subtotal = 0
    for pizza, size, extras in order:
        pizza_price = price(pizza, size)
        extra_price = 0
        for extra in extras:
            if extra == "prosciutto" or extra == "bufala":
                extra_price += PREMIUM_EXTRA
            else:
                extra_price += NORMAL_EXTRA
        if size == "family":
            extra_price = extra_price * 2  
        receipt_lines.append(line((size.capitalize() + " " + pizza), pizza_price + extra_price))
        if len(extras) > 0:
            receipt_lines.append("  + " + ", ".join(extras))
        subtotal += pizza_price + extra_price
    receipt_lines.append("-" * WIDTH)
    receipt_lines.append(line("Subtotal", subtotal))
    # 10 % off for students
    total = subtotal
    if student and total > 0:
        discount = total * 0.1
        receipt_lines.append(line("Student discount", -discount))
        total -= discount
    if delivery:
        if total >= FREE_DELIVERY_FROM:
            receipt_lines.append(line("Delivery", 0))
        else:
            receipt_lines.append(line("Delivery", DELIVERY_FEE))
            total += DELIVERY_FEE
    receipt_lines.append("=" * WIDTH)
    receipt_lines.append(line("Total", total))
    receipt_lines.append(line("of which VAT", (total - total / (1 + VAT_RATE)))) 
    return "\n".join(receipt_lines)


def price(n, s):
    """Return the price of a pizza."""
    if n == "margherita":
        x = 85
    elif n == "vesuvio" or n == "funghi":
        x = 95
    elif n == "capricciosa":
        x = 105
    elif n == "quattro stagioni":
        x = 115
    else:
        raise ValueError("No such pizza: " + n)
    if s == "small":
        x = x * 0.8
    elif s == "family":
        x = x * 2
    return x


def line(text, amount):
    """Return a line of fthe receipt: the text, then the amount, right-aligned"""
    return text.ljust(28) + f"{amount:8.2f}"
