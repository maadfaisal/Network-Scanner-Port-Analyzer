import sys
import time
from datetime import datetime
from colorama import Fore, Style
from tabulate import tabulate

from src.utils import clear_screen, print_banner, print_header, print_success, print_warning, print_error, print_info, get_valid_input, draw_progress_bar
from src.logger import logger
from src.connectivity import get_local_network_info, check_internet_connectivity, measure_latency, run_system_ping
from src.scanner import scan_subnet
from src.ports import run_port_scan
from src.dns import resolve_dns
from src.reports import export_json, export_csv, export_txt
from src.config import SCAN_TYPE_COMMON, SCAN_TYPE_FULL

# Global state to hold scan results for reporting
last_scan_data = {}

def menu_local_network():
    """Displays local network information."""
    clear_screen()
    print_banner()
    print_header("Local Network Information")
    
    info = get_local_network_info()
    for key, value in info.items():
        print(f"{Fore.CYAN}{key.replace('_', ' ').title()}:{Style.RESET_ALL} {value}")
        
    print()
    print_info("Checking Internet Connectivity...")
    if check_internet_connectivity():
        print_success("Internet is reachable (Google DNS pinged successfully).")
    else:
        print_warning("No internet connection detected.")
        
    input(f"\n{Fore.WHITE}Press Enter to return to Main Menu...{Style.RESET_ALL}")

def menu_ping_sweep():
    """Interactive Ping Sweep / Subnet Scan."""
    clear_screen()
    print_banner()
    print_header("Subnet Scanner (Ping Sweep)")
    
    subnet = input(f"{Fore.WHITE}Enter Subnet (e.g., 192.168.1.0/24): {Style.RESET_ALL}").strip()
    if not subnet:
        print_error("Subnet cannot be empty.")
        time.sleep(1)
        return
        
    print_info(f"Scanning subnet {subnet}... This may take a minute.")
    
    # Fake progress bar for UI experience
    for i in range(1, 51):
        draw_progress_bar(i, 50, prefix='Scanning:', suffix='Complete', length=40)
        time.sleep(0.02)
        
    hosts = scan_subnet(subnet)
    
    if not hosts:
        print_warning("No active hosts found or invalid subnet.")
    else:
        print_success(f"Found {len(hosts)} active hosts!")
        table = [[h['ip'], h['hostname']] for h in hosts]
        print(tabulate(table, headers=["IP Address", "Hostname"], tablefmt="fancy_grid"))
        
    input(f"\n{Fore.WHITE}Press Enter to return to Main Menu...{Style.RESET_ALL}")

def menu_port_scan():
    """Interactive Port Scan."""
    global last_scan_data
    clear_screen()
    print_banner()
    print_header("Port Scanner & Service Detection")
    
    target = input(f"{Fore.WHITE}Enter Target IP or Domain: {Style.RESET_ALL}").strip()
    if not target:
        return
        
    scan_type_input = get_valid_input(
        "Select Scan Type - [1] Common Ports, [2] Full Scan (1-65535): ",
        valid_options=[1, 2], type_cast=int
    )
    
    scan_type = SCAN_TYPE_COMMON if scan_type_input == 1 else SCAN_TYPE_FULL
    
    print_info(f"Starting {scan_type} port scan on {target}...")
    
    # UI Progress
    for i in range(1, 101):
        draw_progress_bar(i, 100, prefix='Scanning Ports:', suffix='Complete', length=40)
        time.sleep(0.01)
        
    results = run_port_scan(target, scan_type=scan_type)
    
    if not results:
        print_warning("No open ports found.")
    else:
        print_success(f"Scan complete. Found {len(results)} open/filtered ports.")
        table = [[r['port'], r['status'], r['service'], r['banner'][:30]] for r in results]
        print(tabulate(table, headers=["Port", "Status", "Service", "Banner (Truncated)"], tablefmt="fancy_grid"))
        
        # Save to global state
        last_scan_data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "target": target,
            "scan_type": scan_type,
            "ports": results,
            "local_info": get_local_network_info()
        }
        
    input(f"\n{Fore.WHITE}Press Enter to return to Main Menu...{Style.RESET_ALL}")

def menu_dns_lookup():
    """Interactive DNS & Reverse DNS."""
    clear_screen()
    print_banner()
    print_header("DNS Resolver")
    
    target = input(f"{Fore.WHITE}Enter IP or Hostname to resolve: {Style.RESET_ALL}").strip()
    if target:
        result = resolve_dns(target)
        print()
        print(f"{Fore.CYAN}Target:{Style.RESET_ALL} {result['target']}")
        print(f"{Fore.CYAN}Query Type:{Style.RESET_ALL} {result['type']}")
        print(f"{Fore.CYAN}Resolved To:{Style.RESET_ALL} {result['resolved']}")
        
    input(f"\n{Fore.WHITE}Press Enter to return to Main Menu...{Style.RESET_ALL}")

def menu_connectivity_tests():
    """Interactive Ping and Latency."""
    clear_screen()
    print_banner()
    print_header("Connectivity Tests (Ping & Latency)")
    
    target = input(f"{Fore.WHITE}Enter Target IP or Domain: {Style.RESET_ALL}").strip()
    if not target:
        return
        
    print_info(f"Running ICMP Ping to {target}...")
    ping_results = run_system_ping(target)
    for line in ping_results:
        print(line)
        
    print_info(f"Measuring TCP Latency (Port 80) to {target}...")
    latency_data = measure_latency(target, port=80)
    if latency_data["successful"] > 0:
        print_success(f"Average Latency: {latency_data['avg_latency_ms']:.2f} ms (Min: {latency_data['min_latency_ms']:.2f} ms, Max: {latency_data['max_latency_ms']:.2f} ms)")
    else:
        print_warning("TCP Ping failed. Host might be dropping packets on port 80.")
        
    input(f"\n{Fore.WHITE}Press Enter to return to Main Menu...{Style.RESET_ALL}")

def menu_export_reports():
    """Exports the last scan data."""
    clear_screen()
    print_banner()
    print_header("Generate Reports")
    
    if not last_scan_data:
        print_error("No scan data available. Please run a Port Scan first.")
        input(f"\n{Fore.WHITE}Press Enter to return...{Style.RESET_ALL}")
        return
        
    print_info("Exporting reports to /reports directory...")
    
    txt_file = export_txt(last_scan_data)
    json_file = export_json(last_scan_data)
    csv_file = export_csv(last_scan_data.get("ports", []))
    
    if txt_file: print_success(f"TXT Exported: {txt_file}")
    if json_file: print_success(f"JSON Exported: {json_file}")
    if csv_file: print_success(f"CSV Exported: {csv_file}")
    
    input(f"\n{Fore.WHITE}Press Enter to return to Main Menu...{Style.RESET_ALL}")

def main():
    """Main Application Loop."""
    logger.info("Application started.")
    while True:
        clear_screen()
        print_banner()
        print(f"{Fore.CYAN}  Please select an option from the menu below:\n")
        print(f"  {Fore.YELLOW}[1] {Fore.WHITE}Local Network Info")
        print(f"  {Fore.YELLOW}[2] {Fore.WHITE}Subnet Scanner (Host Discovery)")
        print(f"  {Fore.YELLOW}[3] {Fore.WHITE}Port Scanner & Service Detection")
        print(f"  {Fore.YELLOW}[4] {Fore.WHITE}DNS Lookup / Reverse DNS")
        print(f"  {Fore.YELLOW}[5] {Fore.WHITE}Connectivity Tests (Ping & Latency)")
        print(f"  {Fore.YELLOW}[6] {Fore.WHITE}Generate Reports")
        print(f"  {Fore.RED}[7] {Fore.WHITE}Exit")
        print()
        
        choice = get_valid_input(f"  {Fore.CYAN}Choice: {Style.RESET_ALL}", valid_options=[1, 2, 3, 4, 5, 6, 7], type_cast=int)
        
        if choice == 1:
            menu_local_network()
        elif choice == 2:
            menu_ping_sweep()
        elif choice == 3:
            menu_port_scan()
        elif choice == 4:
            menu_dns_lookup()
        elif choice == 5:
            menu_connectivity_tests()
        elif choice == 6:
            menu_export_reports()
        elif choice == 7:
            print_info("Exiting Network Scanner & Port Analyzer. Goodbye!")
            logger.info("Application exited properly.")
            sys.exit(0)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print_error("\nApplication interrupted by user. Exiting...")
        sys.exit(0)
