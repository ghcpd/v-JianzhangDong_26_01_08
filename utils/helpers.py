def calculate_discount(amount, percent):
    return amount * percent / 100

def format_currency(amount):
    """Format a numeric amount as a USD currency string with 2 decimals."""
    try:
        return f"${amount:,.2f}"
    except Exception:
        return str(amount)
