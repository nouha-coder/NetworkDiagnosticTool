import unittest

from src.network_info import get_network_info


class TestNetworkInfo(unittest.TestCase):

    def test_network_info_contains_required_fields(self):
        result = get_network_info()

        expected_fields = [
            "hostname",
            "local_ip",
            "gateway",
            "operating_system",
            "platform"
        ]

        for field in expected_fields:
            self.assertIn(field, result)

    def test_hostname_is_not_empty(self):
        result = get_network_info()

        self.assertTrue(result["hostname"])


if __name__ == "__main__":
    unittest.main()