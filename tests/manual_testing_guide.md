# Manual Testing Guide

This guide outlines the manual verification steps to ensure the **Network Scanner & Port Analyzer** functions correctly across all modules.

## 1. Local Network Information
- Run Option `1` from the main menu.
- **Expected Outcome:** Displays your current Hostname, Local IP (e.g., `192.168.x.x`), OS Platform, and Python version.
- **Verification:** Check if the Internet Connectivity test says "Internet is reachable".

## 2. Subnet Scanner (Host Discovery)
- Run Option `2` from the main menu.
- Provide your local subnet, for example: `192.168.1.0/24`.
- **Expected Outcome:** Progress bar fills up. A table is rendered showing active IP addresses and their resolved hostnames. Your router (e.g., `192.168.1.1`) should definitely appear.

## 3. Port Scanner & Service Detection
- Run Option `3` from the main menu.
- Target an IP that you own or have permission to scan (e.g., `127.0.0.1` or your router's IP).
- Choose Option `1` (Common Ports).
- **Expected Outcome:** Progress bar completes rapidly. A table displays Open/Filtered ports. For `127.0.0.1`, you might see no ports or specific ports if you run local services. If you scan a server, it should identify the service (e.g., `HTTP` on `80`).

## 4. DNS Resolver
- Run Option `4` from the main menu.
- **Test 1 (Forward):** Enter `google.com`.
- **Expected Outcome:** Resolves to a valid public IP.
- **Test 2 (Reverse):** Enter `8.8.8.8`.
- **Expected Outcome:** Resolves to `dns.google`.

## 5. Connectivity Tests
- Run Option `5` from the main menu.
- Target `cloudflare.com` or `1.1.1.1`.
- **Expected Outcome:** You should see 4 ICMP ping replies. Below that, you should see TCP latency statistics on Port 80 (Average, Min, Max).

## 6. Report Generation
- Run Option `6` from the main menu.
- **Prerequisite:** You must have run a port scan in the current session.
- **Expected Outcome:** Displays success messages for TXT, JSON, and CSV exports.
- **Verification:** Navigate to the `reports/` folder and verify all three files were created and contain accurate data.

## 7. Logging Verification
- After running the tests above, exit the application (Option `7`).
- Navigate to the `logs/` folder.
- Open `app.log`.
- **Expected Outcome:** The file should contain timestamped logs of your actions, including `INFO` and `DEBUG` statements.
