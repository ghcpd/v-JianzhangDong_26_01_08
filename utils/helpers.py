from decimal import Decimal, ROUND_HALF_UP
from typing import Union

Number = Union[Decimal, int, float]


def calculate_discount(amount: Number, percent: Number) -> Decimal:
    """Return the discount amount as Decimal rounded to 2 decimals."""
    amt = Decimal(str(amount))
    pct = Decimal(str(percent))
    discount = (amt * pct / Decimal("100"))
    return discount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def format_currency(amount: Number) -> str:
    """Format number as USD-style currency with 2 decimal places."""
    amt = Decimal(str(amount)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"${amt:,.2f}"

