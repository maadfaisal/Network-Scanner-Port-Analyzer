import unittest
from unittest.mock import patch, MagicMock
from src.ports import scan_port

class TestPorts(unittest.TestCase):

    @patch('src.ports.socket.socket')
    @patch('src.ports.grab_banner')
    @patch('src.ports.identify_service')
    def test_scan_port_open(self, mock_identify, mock_banner, mock_socket):
        # Mock successful socket connection (0 return code from connect_ex)
        mock_sock_instance = MagicMock()
        mock_sock_instance.connect_ex.return_value = 0
        mock_socket.return_value.__enter__.return_value = mock_sock_instance
        
        mock_banner.return_value = "SSH-2.0-OpenSSH"
        mock_identify.return_value = "SSH"
        
        result = scan_port("127.0.0.1", 22)
        
        self.assertEqual(result["port"], 22)
        self.assertEqual(result["status"], "open")
        self.assertEqual(result["service"], "SSH")
        self.assertEqual(result["banner"], "SSH-2.0-OpenSSH")

    @patch('src.ports.socket.socket')
    def test_scan_port_closed(self, mock_socket):
        # Mock connection refused (e.g., 10061 in Windows, 111 in Linux)
        mock_sock_instance = MagicMock()
        mock_sock_instance.connect_ex.return_value = 10061
        mock_socket.return_value.__enter__.return_value = mock_sock_instance
        
        result = scan_port("127.0.0.1", 9999)
        
        self.assertEqual(result["port"], 9999)
        self.assertEqual(result["status"], "closed")

if __name__ == '__main__':
    unittest.main()
