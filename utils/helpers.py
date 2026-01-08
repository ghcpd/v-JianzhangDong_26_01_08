def calculate_discount(amount, percent):
    """Calculate discount amount from a base amount and percentage."""
    return amount * percent / 100


def format_currency(amount, currency='$'):
    """Format amount using two decimal places and an optional currency symbol."""
    return f"{currency}{amount:.2f}"
