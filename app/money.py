from decimal import Decimal, InvalidOperation


def rupees_to_paise(text):
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Amount cannot be blank")

    try:
        amount = Decimal(text)
    except InvalidOperation:
        raise ValueError("Invalid rupee amount")

    if not amount.is_finite():
        raise ValueError("Invalid rupee amount")

    if amount < 0:
        raise ValueError("Amount cannot be negative")

    if amount.as_tuple().exponent < -2:
        raise ValueError("Amount cannot have more than two decimals")

    return int(amount * 100)


def format_rupees(paise):
    if isinstance(paise, bool) or not isinstance(paise, int):
        raise ValueError("Paise must be an integer")

    if paise < 0:
        raise ValueError("Amount cannot be negative")

    rupees = Decimal(paise) / Decimal(100)

    return f"₹{rupees:,.2f}"