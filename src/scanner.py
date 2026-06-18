import socket
import subprocess
import platform
import ipaddress
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any

from src.logger import logger

def ping_host(ip: str, timeout: int = 1) -> bool:
    """
    Pings a host to check if it's alive.
    Handles different OS ping commands (Windows vs Linux/Mac).
    """
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    timeout_param = '-w' if platform.system().lower() == 'windows' else '-W'
    
    # Windows timeout is in milliseconds, Unix is in seconds
    timeout_val = str(timeout * 1000) if platform.system().lower() == 'windows' else str(timeout)
    
    command = ['ping', param, '1', timeout_param, timeout_val, ip]
    
    try:
        # Use subprocess to hide output
        output = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return output.returncode == 0
    except Exception as e:
        logger.error(f"Error pinging {ip}: {e}")
        return False

def resolve_hostname(ip: str) -> str:
    """Attempts to resolve the hostname of an IP."""
    try:
        host, _, _ = socket.gethostbyaddr(ip)
        return host
    except socket.herror:
        return "Unknown"

def scan_subnet(subnet: str) -> List[Dict[str, Any]]:
    """
    Scans a given subnet (e.g., 192.168.1.0/24) for active hosts.
    Uses ThreadPoolExecutor for rapid pinging.
    """
    logger.info(f"Starting subnet scan on {subnet}")
    active_hosts = []
    
    try:
        network = ipaddress.ip_network(subnet, strict=False)
    except ValueError as e:
        logger.error(f"Invalid subnet provided: {e}")
        return active_hosts

    hosts_to_scan = [str(ip) for ip in network.hosts()]
    total_hosts = len(hosts_to_scan)
    
    logger.debug(f"Total hosts to scan: {total_hosts}")

    # Maximum 100 workers to avoid overwhelming the system
    max_workers = min(100, total_hosts)
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_ip = {executor.submit(ping_host, ip): ip for ip in hosts_to_scan}
        
        for future in as_completed(future_to_ip):
            ip = future_to_ip[future]
            try:
                is_alive = future.result()
                if is_alive:
                    logger.debug(f"Host {ip} is alive")
                    hostname = resolve_hostname(ip)
                    active_hosts.append({
                        "ip": ip,
                        "hostname": hostname
                    })
            except Exception as exc:
                logger.error(f"IP {ip} generated an exception during ping: {exc}")
                
    # Sort by IP address
    active_hosts = sorted(active_hosts, key=lambda x: ipaddress.IPv4Address(x['ip']))
    logger.info(f"Subnet scan complete. Found {len(active_hosts)} active hosts.")
    
    return active_hosts
