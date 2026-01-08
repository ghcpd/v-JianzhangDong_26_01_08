import re

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def is_email_valid(email: str) -> bool:
    """Return True when the provided string looks like an email address.

    This is a lightweight check intended for simple validation; it is not a
    full RFC-compliant parser.
    """
    if not isinstance(email, str):
        return False
    return bool(_EMAIL_RE.match(email))
