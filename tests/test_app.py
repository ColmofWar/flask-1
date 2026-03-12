import unittest
from app import app

class TestApp(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.client.testing = True

    def test_index_get(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Currency Converter', response.data)

    def test_invalid_currency(self):
        response = self.client.post('/', data={
            'from_currency': 'XXX',
            'to_currency': 'YYY',
            'amount': '100'
        })
        self.assertIn(b'Invalid currency code', response.data)

    def test_invalid_amount(self):
        response = self.client.post('/', data={
            'from_currency': 'USD',
            'to_currency': 'EUR',
            'amount': '-5'
        })
        self.assertIn(b'Amount must be a valid non-negative number.', response.data)

if __name__ == '__main__':
    unittest.main()
