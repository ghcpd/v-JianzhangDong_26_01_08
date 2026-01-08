import re

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def is_email_valid(email: str) -> bool:
    """Return True when email looks like a valid email address."""
    if not isinstance(email, str):
        return False
    return bool(_EMAIL_RE.match(email))
