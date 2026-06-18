import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any

from src.logger import logger
from src.config import COMMON_PORTS, SCAN_TYPE_COMMON, SCAN_TYPE_FULL, SCAN_TYPE_CUSTOM, DEFAULT_TIMEOUT
from src.services import grab_banner, identify_service

def scan_port(ip: str, port: int, timeout: float = DEFAULT_TIMEOUT) -> Dict[str, Any]:
    """
    Scans a single port to determine if it is open, closed, or filtered.
    Also attempts banner grabbing if the port is open.
    """
    logger.debug(f"Scanning port {port} on {ip}")
    result = {
        "port": port,
        "status": "closed",
        "service": "Unknown",
        "banner": ""
    }
    
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            response = s.connect_ex((ip, port))
            
            if response == 0:
                result["status"] = "open"
                result["banner"] = grab_banner(ip, port, timeout)
                result["service"] = identify_service(port, result["banner"])
            elif response in [11, 10060]: # Timeout errors often mean filtered
                result["status"] = "filtered"
    except socket.error as e:
        logger.error(f"Socket error on port {port}: {e}")
        result["status"] = "filtered"
        
    return result

def run_port_scan(ip: str, scan_type: str = SCAN_TYPE_COMMON, custom_ports: List[int] = None, timeout: float = DEFAULT_TIMEOUT) -> List[Dict[str, Any]]:
    """
    Runs a multithreaded port scan against the target IP.
    """
    logger.info(f"Starting port scan on {ip} with type '{scan_type}'")
    
    ports_to_scan = []
    if scan_type == SCAN_TYPE_COMMON:
        ports_to_scan = list(COMMON_PORTS.keys())
    elif scan_type == SCAN_TYPE_FULL:
        ports_to_scan = list(range(1, 65536))
    elif scan_type == SCAN_TYPE_CUSTOM and custom_ports:
        ports_to_scan = custom_ports
    else:
        logger.warning("Invalid scan type or missing custom ports, defaulting to common ports.")
        ports_to_scan = list(COMMON_PORTS.keys())

    results = []
    
    # Use ThreadPoolExecutor for concurrent scanning
    max_workers = min(100, len(ports_to_scan)) if ports_to_scan else 10
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_port = {executor.submit(scan_port, ip, port, timeout): port for port in ports_to_scan}
        
        for future in as_completed(future_to_port):
            port = future_to_port[future]
            try:
                data = future.result()
                if data["status"] in ["open", "filtered"]:
                    results.append(data)
            except Exception as exc:
                logger.error(f"Port {port} generated an exception: {exc}")
                
    # Sort results by port number
    results = sorted(results, key=lambda k: k['port'])
    logger.info(f"Completed port scan on {ip}. Found {len(results)} open/filtered ports.")
    
    return results
