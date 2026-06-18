"""
Configuration module for the Network Scanner & Port Analyzer.
Defines constants, default paths, and port mappings.
"""
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
LOGS_DIR = BASE_DIR / "logs"
REPORTS_DIR = BASE_DIR / "reports"

# Ensure directories exist
LOGS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)

# Default Timeouts
DEFAULT_TIMEOUT = 1.0  # seconds for socket operations
PING_TIMEOUT = 2.0    # seconds for ICMP ping

# Port Configurations
COMMON_PORTS = {
    20: "FTP-DATA",
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    389: "LDAP",
    443: "HTTPS",
    445: "SMB",
    465: "SMTPS",
    587: "SMTP (Submission)",
    993: "IMAPS",
    995: "POP3S",
    1433: "MSSQL",
    1521: "ORACLE",
    3306: "MYSQL",
    3389: "RDP",
    5432: "POSTGRESQL",
    5900: "VNC",
    6379: "REDIS",
    8080: "HTTP-PROXY",
    27017: "MONGODB"
}

# Scan Types
SCAN_TYPE_COMMON = "common"
SCAN_TYPE_FULL = "full"
SCAN_TYPE_CUSTOM = "custom"

# Risk Classifications
HIGH_RISK_PORTS = [23, 21, 25, 445, 3389]
MEDIUM_RISK_PORTS = [22, 1433, 3306, 5432, 27017, 6379]

def get_port_description(port: int) -> str:
    """Returns the service name for a given port, or 'Unknown'."""
    return COMMON_PORTS.get(port, "Unknown")
