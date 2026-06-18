import unittest
from unittest.mock import patch, MagicMock
from src.connectivity import check_internet_connectivity, get_local_network_info

class TestConnectivity(unittest.TestCase):

    @patch('src.connectivity.socket.socket')
    def test_check_internet_connectivity_success(self, mock_socket):
        # Mock successful connection
        mock_sock_instance = MagicMock()
        mock_socket.return_value.__enter__.return_value = mock_sock_instance
        
        result = check_internet_connectivity()
        self.assertTrue(result)
        mock_sock_instance.connect.assert_called_with(("8.8.8.8", 53))

    @patch('src.connectivity.socket.socket')
    def test_check_internet_connectivity_failure(self, mock_socket):
        import socket
        # Mock connection failure
        mock_sock_instance = MagicMock()
        mock_sock_instance.connect.side_effect = socket.error("Connection failed")
        mock_socket.return_value.__enter__.return_value = mock_sock_instance
        
        result = check_internet_connectivity()
        self.assertFalse(result)

    def test_get_local_network_info(self):
        info = get_local_network_info()
        self.assertIn('hostname', info)
        self.assertIn('local_ip', info)
        self.assertIn('os_platform', info)

if __name__ == '__main__':
    unittest.main()
