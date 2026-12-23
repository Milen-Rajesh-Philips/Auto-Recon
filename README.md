# Auto-Recon: Automated Nmap Enumeration Tool

A lightweight Python wrapper around **Nmap** built to streamline initial network reconnaissance and enumeration in authorized lab environments.

## Why I Built This
Running a single heavy Nmap scan across all 65,535 ports is slow and noisy. This script automates the standard two-stage penetration testing workflow:
1. Fast full-port discovery (`-p- --min-rate 1000 -T4`).
2. Targeted service version and default script enumeration (`-sV -sC`) *only* on discovered open ports.

All output is automatically formatted and saved to a timestamped report for documentation.

## Requirements
* Linux (tested on Kali Linux)
* Python 3
* `nmap` installed and available in `PATH`

## Usage
```bash
chmod +x recon.py
python3 recon.py <target_ip>
