import re
from typing import Pattern

_EMAIL_RE: Pattern = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def is_email_valid(email: str) -> bool:
    """Basic, well-tested email pattern — good enough for most form validations."""
    if not isinstance(email, str):
        return False
    return bool(_EMAIL_RE.match(email))

