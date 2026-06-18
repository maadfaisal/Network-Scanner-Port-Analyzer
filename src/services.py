import socket
from src.logger import logger

def grab_banner(ip: str, port: int, timeout: float = 2.0) -> str:
    """
    Attempts to grab the service banner from a given IP and port.
    """
    logger.debug(f"Attempting banner grab on {ip}:{port}")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            s.connect((ip, port))
            
            # For HTTP/HTTPS, we might need to send a basic request first
            if port in [80, 443, 8080]:
                s.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
            
            # Wait for response
            banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
            if banner:
                # Return just the first line for a cleaner output
                return banner.split('\n')[0].strip()
            return "No banner returned"
    except socket.timeout:
        logger.debug(f"Banner grab timed out for {ip}:{port}")
        return "Timeout"
    except ConnectionRefusedError:
        logger.debug(f"Connection refused during banner grab on {ip}:{port}")
        return "Connection Refused"
    except Exception as e:
        logger.error(f"Error grabbing banner for {ip}:{port}: {e}")
        return "Error"

def identify_service(port: int, banner: str) -> str:
    """
    Identifies service based on port and banner information.
    """
    from src.config import get_port_description
    
    base_service = get_port_description(port)
    
    if banner and banner not in ["Timeout", "Connection Refused", "Error", "No banner returned"]:
        # Basic heuristic
        banner_lower = banner.lower()
        if "ssh" in banner_lower:
            return "SSH"
        elif "http" in banner_lower:
            return "HTTP"
        elif "ftp" in banner_lower:
            return "FTP"
        elif "smtp" in banner_lower:
            return "SMTP"
            
    return base_service
