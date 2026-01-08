from utils.helpers import calculate_discount, format_currency
from utils.validators import is_email_valid


def test_calculate_discount():
    assert calculate_discount(100, 10) == 10


def test_format_currency():
    assert format_currency(12) == "$12.00"
    assert format_currency(12.345) == "$12.35"


def test_is_email_valid():
    assert is_email_valid("alice@example.com")
    assert not is_email_valid("not-an-email")
    assert not is_email_valid(None)