import socket
import platform
import subprocess
import time
from typing import Dict, Any, List
from src.logger import logger

def get_local_network_info() -> Dict[str, str]:
    """
    Retrieves local network information such as hostname and local IP.
    """
    logger.info("Gathering local network information.")
    info = {
        "hostname": socket.gethostname(),
        "local_ip": "Unknown",
        "os_platform": platform.platform(),
        "python_version": platform.python_version()
    }
    
    try:
        # A trick to get the primary local IP address that routes to the internet
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            info["local_ip"] = s.getsockname()[0]
    except Exception as e:
        logger.error(f"Failed to get local IP: {e}")
        # Fallback
        try:
            info["local_ip"] = socket.gethostbyname(info["hostname"])
        except Exception:
            pass
            
    return info

def check_internet_connectivity() -> bool:
    """
    Checks if the machine has active internet connectivity via Google DNS.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(2.0)
            s.connect(("8.8.8.8", 53))
            return True
    except socket.error:
        return False

def measure_latency(host: str, port: int = 80, count: int = 4) -> Dict[str, Any]:
    """
    Measures TCP socket latency to a specific host and port.
    """
    logger.info(f"Measuring latency to {host}:{port}")
    latencies = []
    
    for _ in range(count):
        try:
            start_time = time.time()
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(2.0)
                s.connect((host, port))
            end_time = time.time()
            
            latency_ms = (end_time - start_time) * 1000
            latencies.append(latency_ms)
        except socket.error:
            pass
            
    result = {
        "host": host,
        "port": port,
        "attempts": count,
        "successful": len(latencies),
        "min_latency_ms": min(latencies) if latencies else None,
        "max_latency_ms": max(latencies) if latencies else None,
        "avg_latency_ms": sum(latencies)/len(latencies) if latencies else None
    }
    
    return result

def run_system_ping(target: str, count: int = 4) -> List[str]:
    """
    Runs the OS-level ping command and returns the string output.
    """
    logger.info(f"Running system ping to {target}")
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, str(count), target]
    
    try:
        output = subprocess.check_output(command, universal_newlines=True)
        return output.splitlines()
    except subprocess.CalledProcessError as e:
        logger.error(f"Ping command failed: {e}")
        return [f"Ping to {target} failed or timed out."]
