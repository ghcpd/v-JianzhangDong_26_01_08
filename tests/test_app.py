import unittest
from utils.validators import is_email_valid
from utils.helpers import calculate_discount, format_currency

class TestApp(unittest.TestCase):
    def test_email_valid(self):
        self.assertTrue(is_email_valid('test@example.com'))
        self.assertFalse(is_email_valid('invalid'))

    def test_calculate_discount(self):
        self.assertEqual(calculate_discount(100, 10), 10)

    def test_format_currency(self):
        self.assertEqual(format_currency(10.5), '$10.50')

if __name__ == '__main__':
    unittest.main()