import unittest
from unittest.mock import patch, Mock

from src.ping_test import ping_device


class TestPing(unittest.TestCase):

    @patch("src.ping_test.subprocess.run")
    def test_ping_returns_expected_data(self, mock_run):
        mock_result = Mock()
        mock_result.stdout = (
            "4 packets transmitted, 4 packets received, "
            "0.0% packet loss\n"
            "round-trip min/avg/max/stddev = 1.0/2.0/3.0/0.5 ms"
        )
        mock_run.return_value = mock_result

        result = ping_device("192.168.1.10")

        self.assertEqual(result["ip"], "192.168.1.10")
        self.assertEqual(result["status"], "Online")
        self.assertEqual(result["packet_loss"], 0.0)
        self.assertEqual(result["sent"], 4)
        self.assertEqual(result["received"], 4)


if __name__ == "__main__":
    unittest.main()