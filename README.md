# Linux Privilege Escalation Automation Toolkit

## Project Overview
This tool is an automated security scanner designed to detect common Linux privilege escalation vectors. It performs read-only analysis to identify misconfigurations that could allow an attacker to gain root access.

## Features
- **SUID/SGID Discovery**: Finds dangerous binaries (GTFOBins).
- **Weak Permissions**: Scans for world-writable files in critical paths.
- **Service Audit**: Checks systemd and sudo configurations.
- **Cron Jobs**: Detects writable scripts executed by root.
- **Kernel Exploits**: Version-based vulnerability detection (DirtyCow, DirtyPipe, etc.).

## Usage

```bash
# 1. Clone the repository
git clone https://github.com/Coder-Jay00/Linux_PrivEsc.git
cd Linux_PrivEsc

# 2. Run the scanner
python3 main.py
```

## Output
Results are displayed in the terminal and saved to `reports/scan_report.txt`.
