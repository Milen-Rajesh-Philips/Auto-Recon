#!/usr/bin/env python3
import subprocess
import sys
import re
from datetime import datetime

def run_command(cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 recon.py <target_ip>")
        sys.exit(1)

    target = sys.argv[1]
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_file = f"recon_{target}_{timestamp}.txt"

    print(f"[*] Starting fast port scan on {target}...")
    fast_scan = run_command(f"nmap -p- --min-rate 1000 -T4 {target}")
    
    # Extract open port numbers using regex
    open_ports = re.findall(r"(\d+)/tcp\s+open", fast_scan)
    
    if not open_ports:
        print("[-] No open TCP ports found.")
        sys.exit(0)

    ports_str = ",".join(open_ports)
    print(f"[+] Open ports found: {ports_str}")
    print(f"[*] Running detailed service & script scan on open ports...")

    detailed_scan = run_command(f"nmap -sV -sC -p {ports_str} {target}")

    with open(report_file, "w") as f:
        f.write(f"=== Automated Recon Report for {target} ===\n")
        f.write(f"Date: {timestamp}\n")
        f.write(f"Open Ports: {ports_str}\n\n")
        f.write(detailed_scan)

    print(f"[+] Scan complete! Report saved to: {report_file}")

if __name__ == "__main__":
    main()
