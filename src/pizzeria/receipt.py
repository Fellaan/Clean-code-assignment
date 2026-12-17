"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    receipt_lines = []
    subtotal = 0
    # order is a list of (pizza, size, extras)
    for o in order:
        pizza_price = price(o[0], o[1])
        extra_price = 0
        for x in o[2]:
            if x == "prosciutto" or x == "bufala":
                extra_price += 25
            else:
                extra_price += 10
        if o[1] == "family":
            extra_price = extra_price * 2
        receipt_lines.append((o[1].capitalize() + " " + o[0]).ljust(28) + f"{pizza_price + extra_price:8.2f}")
        if len(o[2]) > 0:
            receipt_lines.append("  + " + ", ".join(o[2]))
        subtotal += pizza_price + extra_price
    receipt_lines.append("-" * 36)
    receipt_lines.append("Subtotal".ljust(28) + f"{subtotal:8.2f}")
    # 10 % off for students and seniors
    total = subtotal
    if student and total > 0:
        discount = total * 0.1
        receipt_lines.append("Student discount".ljust(28) + f"{-discount:8.2f}")
        total -= discount
    if delivery:
        if total >= 300:
            receipt_lines.append("Delivery".ljust(28) + f"{0:8.2f}")
        else:
            receipt_lines.append("Delivery".ljust(28) + f"{49:8.2f}")
            total += 49
    receipt_lines.append("=" * 36)
    receipt_lines.append("Total".ljust(28) + f"{total:8.2f}")
    receipt_lines.append("of which VAT".ljust(28) + f"{total - total / 1.12:8.2f}")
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
    # x = x * 1.25 for the big one, if we get bigger boxes
    return x
