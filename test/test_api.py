import unittest
from unittest.mock import Mock, patch

import requests

from api_client import fetch_weather


class TestFetchWeather(unittest.TestCase):

    @staticmethod
    def make_response(status_code, headers=None):
        response = Mock()
        response.status_code = status_code
        response.headers = headers or {}
        response.json.return_value = {"current": {}}

        if status_code >= 400:
            response.raise_for_status.side_effect = requests.HTTPError(
                f"HTTP {status_code}", response=response
            )

        return response

    @patch("api_client.time.sleep")
    @patch("api_client.requests.get")
    def test_retries_retryable_http_error(self, get, sleep):
        get.side_effect = [
            self.make_response(503, {"Retry-After": "5"}),
            self.make_response(200),
        ]

        result = fetch_weather(17.385, 78.4867)

        self.assertEqual(result, {"current": {}})
        self.assertEqual(get.call_count, 2)
        sleep.assert_called_once_with(5)

    @patch("api_client.time.sleep")
    @patch("api_client.requests.get")
    def test_does_not_retry_non_retryable_http_error(self, get, sleep):
        get.return_value = self.make_response(400)

        with self.assertRaises(requests.HTTPError):
            fetch_weather(17.385, 78.4867)

        get.assert_called_once()
        sleep.assert_not_called()


if __name__ == "__main__":
    unittest.main()