import pytest
from utils.helpers import calculate_discount, format_currency


def test_calculate_discount():
    assert calculate_discount(100, 10) == 10
    assert calculate_discount(200, 0) == 0


def test_format_currency_default():
    assert format_currency(12) == "$12.00"
    assert format_currency(12.345) == "$12.35"  # rounds to 2 decimals


def test_format_currency_custom_symbol():
    assert format_currency(5, "€") == "€5.00"