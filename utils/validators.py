import re

EMAIL_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')


def is_email_valid(email):
    """Return True if the given email matches a basic email pattern."""
    return bool(EMAIL_RE.match(email))
