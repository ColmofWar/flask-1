import unittest
from unittest.mock import patch
from utils.currency_utils import fetch_accepted_currencies

class TestCurrencyUtils(unittest.TestCase):
    @patch('utils.currency_utils.requests.get')
    def test_fetch_accepted_currencies_success(self, mock_get):
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = {
            'success': True,
            'currencies': {'USD': {}, 'EUR': {}, 'JPY': {}}
        }
        result = fetch_accepted_currencies('http://fakeapi', 'fakekey')
        self.assertEqual(result, {'USD', 'EUR', 'JPY'})

    @patch('utils.currency_utils.requests.get')
    def test_fetch_accepted_currencies_failure(self, mock_get):
        mock_get.side_effect = Exception('API error')
        result = fetch_accepted_currencies('http://fakeapi', 'fakekey')
        self.assertEqual(result, set())

if __name__ == '__main__':
    unittest.main()
