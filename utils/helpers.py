def calculate_discount(amount, percent):
    """Return the discount amount for a given percent (numeric inputs expected)."""
    return amount * percent / 100


def format_currency(amount, symbol="$"):
    """Format a numeric amount as currency with two decimal places."""
    try:
        return f"{symbol}{float(amount):.2f}"
    except (TypeError, ValueError):
        raise ValueError("amount must be a number")
