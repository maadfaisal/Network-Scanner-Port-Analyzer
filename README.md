<div align="center">

# 🌐 Network Scanner & Port Analyzer

A professional, Python-based CLI network diagnostic tool designed to perform rapid host discovery, comprehensive port scanning, service banner grabbing, and advanced connectivity testing. 

[![Python Version](https://img.shields.io/badge/python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)]()
[![Status](https://img.shields.io/badge/status-active-success.svg)]()

</div>

---

## 📖 Project Description

Developed as a powerful troubleshooting utility, the **Network Scanner & Port Analyzer** provides network engineers and systems administrators with a lightweight, standalone tool to diagnose connectivity issues. It mirrors the triage process of a Microsoft Technical Support Engineer investigating network anomalies.

Rather than relying on heavy GUI applications like Nmap's Zenmap, this tool offers a rapid, interactive CLI dashboard powered by multithreaded Python socket programming. It aggregates essential telemetry—from simple ICMP ping sweeps to granular TCP handshake latency measurements—and exports professional reports (JSON, CSV, TXT) for post-incident analysis.

## ✨ Features

*   **🔍 Subnet Sweeping (Host Discovery):** Scans entire IPv4 subnets using concurrent ICMP ping requests to rapidly identify active hosts and resolve their DNS names.
*   **🚪 Port Scanning & Classification:** Performs highly parallelized TCP connect scans to determine if ports are `Open`, `Closed`, or `Filtered` (detecting firewall drops).
*   **📡 Service Banner Grabbing:** Interacts with open ports to extract service banners, heuristically identifying underlying software (e.g., SSH, HTTP, FTP).
*   **🌐 DNS Utilities:** Performs Forward (Hostname to IP) and Reverse (IP to Hostname) DNS lookups to diagnose Layer 7 resolution issues.
*   **⏱️ TCP Latency Measurement:** Evaluates transport-layer performance by timing TCP 3-way handshakes to specific ports, bypassing ICMP blocking.
*   **📄 Professional Reporting:** One-click export to comprehensive `TXT`, structured `JSON`, and tabular `CSV` formats inside the `reports/` directory.
*   **🎨 Interactive CLI:** Features a rich, colored console interface (`colorama`), ASCII banners, interactive menus, and dynamic progress bars.
*   **📝 Robust Logging:** Implements rotating file logs (`logs/app.log`) for detailed execution tracking and debugging.

## 📸 Screenshots

![Main Menu](screenshots/main_menu.png)
*The interactive CLI menu, highlighting professional colors and available diagnostic modules.*

![Port Scan](screenshots/port_scan.png)
*Output of the Port Scanner module showing discovered services and grabbed banners.*

## ⚙️ Installation

1.  **Clone the repository:**
    ```cmd
    git clone https://github.com/maadfaisal/Network-Scanner-Port-Analyzer.git
    cd Network-Scanner-Port-Analyzer
    ```

2.  **Ensure Python 3.12+ is installed:**
    Verify your installation by running:
    ```cmd
    python --version
    ```

3.  **Install Required Dependencies:**
    It is recommended to use a virtual environment.
    ```cmd
    pip install -r requirements.txt
    ```

## 🚀 Usage

Run the main application script from the root of the project:

```cmd
python src/main.py
```

Follow the on-screen interactive menu. For example, to scan your local network for active devices, select option `2` and enter your subnet (e.g., `192.168.1.0/24`). To export findings, select option `6`.

## 📂 Folder Structure

```text
Network-Scanner-Port-Analyzer/
│
├── src/
│   ├── __init__.py
│   ├── config.py         # Port mappings and timeout configurations
│   ├── utils.py          # UI helpers (Colors, Animations, formatting)
│   ├── logger.py         # Rotating file logger setup
│   ├── scanner.py        # ICMP Ping sweeps and Host Discovery
│   ├── ports.py          # Multithreaded TCP connect scanning
│   ├── services.py       # Banner grabbing and service heuristics
│   ├── dns.py            # Forward and Reverse DNS logic
│   ├── connectivity.py   # Latency measurement and local network info
│   ├── reports.py        # TXT/JSON/CSV export engine
│   └── main.py           # Entry point & Interactive CLI Menu
│
├── docs/                 # Workflow & Protocol documentation
├── screenshots/          # Application screenshots
├── reports/              # Generated TXT, JSON, and CSV reports
├── logs/                 # Application log files
├── tests/                # Unit tests and manual testing guide
├── requirements.txt      # Python dependencies
├── INTERVIEW_GUIDE.md    # 100 Microsoft-style interview questions & answers
├── CONTRIBUTING.md       # Contribution guidelines
├── COMMIT_HISTORY.md     # Progressive development history log
├── LICENSE               # MIT License
└── README.md             # Project documentation
```

## 🔮 Future Improvements

*   **OS Fingerprinting:** Analyze TTL and TCP Window Sizes to guess the target OS (Windows vs Linux).
*   **SYN Stealth Scanning:** Implement raw sockets to perform half-open SYN scans without completing the TCP handshake.
*   **Vulnerability Mapping:** Cross-reference discovered service banners with a local CVE database to flag known vulnerabilities.
*   **GUI Implementation:** Build a PyQt5 frontend for users who prefer graphical interfaces over the CLI.

## 🎓 Learning Outcomes

Building this project provided deep, practical experience in:
*   **Network Programming:** Mastering the Python `socket` module to manipulate raw network connections and interpret TCP/IP behavior.
*   **Concurrency:** Utilizing `concurrent.futures.ThreadPoolExecutor` to handle thousands of I/O bound network requests simultaneously, drastically reducing scan times.
*   **Diagnostic Troubleshooting:** Formalizing the mental models used by Support Engineers (OSI model layers, distinguishing between DNS failures, ICMP blocks, and TCP filtered ports).
*   **Software Engineering:** Structuring a clean, modular Python codebase with distinct responsibilities (Data Collection vs UI vs Reporting).

## 🤝 Acknowledgements

*   Inspiration drawn from standard Network Engineering workflows and the core concepts behind tools like Nmap and Wireshark.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
