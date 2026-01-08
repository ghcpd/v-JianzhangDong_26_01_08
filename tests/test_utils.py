from decimal import Decimal
from utils import helpers, validators


def test_calculate_discount_with_decimal_and_float():
    assert helpers.calculate_discount(Decimal('100.00'), 10) == Decimal('10.00')
    assert helpers.calculate_discount(100, 12.5) == Decimal('12.50')


def test_format_currency():
    assert helpers.format_currency(Decimal('1234.5')) == "$1,234.50"
    assert helpers.format_currency(0) == "$0.00"


def test_is_email_valid():
    assert validators.is_email_valid('alice@example.com')
    assert not validators.is_email_valid('not-an-email')
    assert not validators.is_email_valid(None)
