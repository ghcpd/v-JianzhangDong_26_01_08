"""Validation utilities for user inputs."""
import re
from typing import Optional


def is_email_valid(email: str) -> bool:
    """Validate email format using regex pattern.
    
    Args:
        email: Email string to validate.
    
    Returns:
        bool: True if email is valid, False otherwise.
    """
    if not email or not isinstance(email, str):
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))
