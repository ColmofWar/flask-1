import unittest
from utils.validation_utils import is_valid_currency_code

class TestValidationUtils(unittest.TestCase):
    def setUp(self):
        self.accepted = {'USD', 'EUR', 'JPY'}

    def test_valid_code(self):
        self.assertTrue(is_valid_currency_code('USD', self.accepted))
        self.assertTrue(is_valid_currency_code('EUR', self.accepted))

    def test_invalid_code_format(self):
        self.assertFalse(is_valid_currency_code('usd', self.accepted))
        self.assertFalse(is_valid_currency_code('US', self.accepted))
        self.assertFalse(is_valid_currency_code('USDD', self.accepted))
        self.assertFalse(is_valid_currency_code('123', self.accepted))

    def test_not_in_accepted(self):
        self.assertFalse(is_valid_currency_code('GBP', self.accepted))

if __name__ == '__main__':
    unittest.main()
