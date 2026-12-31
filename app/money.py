def rupees_to_paise(amount):
    if not isinstance(amount, str):
        raise ValueError("Amount must be a string")

    try:
        rupees = float(amount)
    except ValueError:
        raise ValueError("Invalid rupee amount")

    if rupees < 0:
        raise ValueError("Amount cannot be negative")

    return round(rupees * 100)

def format_rupees(paise):
    if not isinstance(paise, int):
        raise ValueError("Paise must be an integer")

    if paise < 0:
        raise ValueError("Amount cannot be negative")

    rupees = paise / 100

    return f"₹{rupees:,.2f}"