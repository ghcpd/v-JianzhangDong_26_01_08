"""Helper utilities for calculations and formatting."""
from typing import Union


def calculate_discount(amount: Union[int, float], percent: Union[int, float]) -> float:
    """Calculate discount amount.
    
    Args:
        amount: Original amount (numeric).
        percent: Discount percentage (0-100).
    
    Returns:
        float: Discount amount.
    
    Raises:
        ValueError: If percent is not between 0 and 100.
    """
    if percent < 0 or percent > 100:
        raise ValueError("Discount percent must be between 0 and 100")
    return float(amount * percent / 100)


def format_currency(amount: Union[int, float]) -> str:
    """Format amount as currency string.
    
    Args:
        amount: Numeric amount to format.
    
    Returns:
        str: Formatted string with $ prefix and 2 decimal places.
    """
    return f"${amount:.2f}"
