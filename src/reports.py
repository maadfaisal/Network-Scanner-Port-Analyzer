import json
import csv
from datetime import datetime
from typing import Dict, Any, List
from src.config import REPORTS_DIR
from src.logger import logger

def generate_report_filename(extension: str) -> str:
    """Generates a timestamped filename for a report."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return REPORTS_DIR / f"network_scan_report_{timestamp}.{extension}"

def export_json(data: Dict[str, Any]) -> str:
    """Exports scan data to a JSON file."""
    filename = generate_report_filename("json")
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        logger.info(f"Report successfully saved to {filename}")
        return str(filename)
    except Exception as e:
        logger.error(f"Failed to export JSON report: {e}")
        return ""

def export_csv(ports_data: List[Dict[str, Any]]) -> str:
    """Exports port scan data to a CSV file."""
    if not ports_data:
        logger.warning("No port data provided for CSV export.")
        return ""
        
    filename = generate_report_filename("csv")
    try:
        keys = ports_data[0].keys()
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            dict_writer = csv.DictWriter(f, fieldnames=keys)
            dict_writer.writeheader()
            dict_writer.writerows(ports_data)
        logger.info(f"Report successfully saved to {filename}")
        return str(filename)
    except Exception as e:
        logger.error(f"Failed to export CSV report: {e}")
        return ""

def export_txt(data: Dict[str, Any]) -> str:
    """Exports scan data to a professional plain text file."""
    filename = generate_report_filename("txt")
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write(" " * 15 + "NETWORK SCAN & PORT ANALYSIS REPORT\n")
            f.write("=" * 60 + "\n\n")
            
            f.write(f"Generated On: {data.get('timestamp', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))}\n\n")
            
            f.write("--- LOCAL NETWORK INFO ---\n")
            local_info = data.get("local_info", {})
            for k, v in local_info.items():
                f.write(f"{k.capitalize()}: {v}\n")
            f.write("\n")
            
            f.write("--- PORT SCAN RESULTS ---\n")
            ports = data.get("ports", [])
            if ports:
                f.write(f"{'PORT':<10} {'STATUS':<12} {'SERVICE':<20} {'BANNER'}\n")
                f.write("-" * 60 + "\n")
                for p in ports:
                    banner = p.get('banner', '').replace('\n', ' ')[:30]
                    f.write(f"{p['port']:<10} {p['status']:<12} {p['service']:<20} {banner}\n")
            else:
                f.write("No port data available.\n")
                
        logger.info(f"Report successfully saved to {filename}")
        return str(filename)
    except Exception as e:
        logger.error(f"Failed to export TXT report: {e}")
        return ""
