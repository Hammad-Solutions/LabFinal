"""Delivery rates in rupees per parcel."""

RATES = {"standard": 100, "priority": 150, "express": 200}


def calculate_fee(kind: str, quantity: int) -> int:
    """Return the total fee for a positive number of parcels."""
    if not isinstance(kind, str) or kind not in RATES:
        raise ValueError("Unknown delivery type.")

    # A JSON true or false must not count as a parcel.
    if type(quantity) is not int or quantity < 1:
        raise ValueError("Quantity must be a positive integer.")

    return RATES[kind] * quantity
