import socket
from src.logger import logger
from typing import Dict, Any

def resolve_dns(target: str) -> Dict[str, Any]:
    """
    Performs DNS resolution (forward or reverse depending on input).
    """
    logger.info(f"Performing DNS resolution for: {target}")
    result = {
        "target": target,
        "type": "Unknown",
        "resolved": "Failed"
    }

    try:
        # Check if target is an IP (Reverse DNS)
        socket.inet_aton(target)
        result["type"] = "Reverse (IP to Hostname)"
        try:
            host, _, _ = socket.gethostbyaddr(target)
            result["resolved"] = host
            logger.debug(f"Resolved {target} to hostname: {host}")
        except socket.herror as e:
            logger.error(f"Reverse DNS failed for {target}: {e}")
            result["resolved"] = "Unknown Host"

    except socket.error:
        # Target is a Hostname (Forward DNS)
        result["type"] = "Forward (Hostname to IP)"
        try:
            ip = socket.gethostbyname(target)
            result["resolved"] = ip
            logger.debug(f"Resolved {target} to IP: {ip}")
        except socket.gaierror as e:
            logger.error(f"Forward DNS failed for {target}: {e}")
            result["resolved"] = "Resolution Failed"

    return result
