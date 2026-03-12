import unittest
from unittest.mock import patch
from utils.api_ping import ping_api

class TestApiPing(unittest.TestCase):
    @patch('utils.api_ping.requests.get')
    def test_ping_api_online(self, mock_get):
        mock_get.return_value.status_code = 200
        self.assertEqual(ping_api('http://fakeapi'), 'API Online')

    @patch('utils.api_ping.requests.get')
    def test_ping_api_down(self, mock_get):
        mock_get.return_value.status_code = 500
        self.assertEqual(ping_api('http://fakeapi'), 'API Down')

    @patch('utils.api_ping.requests.get')
    def test_ping_api_exception(self, mock_get):
        mock_get.side_effect = Exception('Network error')
        self.assertEqual(ping_api('http://fakeapi'), 'API Down')

if __name__ == '__main__':
    unittest.main()
