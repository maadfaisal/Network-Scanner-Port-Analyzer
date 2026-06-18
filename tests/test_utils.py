import unittest
from src.config import get_port_description

class TestUtils(unittest.TestCase):

    def test_get_port_description(self):
        self.assertEqual(get_port_description(80), "HTTP")
        self.assertEqual(get_port_description(443), "HTTPS")
        self.assertEqual(get_port_description(99999), "Unknown")

if __name__ == '__main__':
    unittest.main()
