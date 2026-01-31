#!/usr/bin/env python3
import sys
import modules.suid
import modules.permissions
import modules.services
import modules.cron
import modules.kernel
import utils.report
import utils.system_info

def main():
    print("==================================================")
    print("   Linux Privilege Escalation Automation Toolkit  ")
    print("==================================================")
    
    # Step 1: System Info
    sys_info = utils.system_info.collect()
    print(f"[+] System: {sys_info.get('os', 'Unknown')} | Kernel: {sys_info.get('kernel', 'Unknown')}")
    print(f"[+] Current User: {sys_info.get('user', 'Unknown')} (uid={sys_info.get('uid', 'Unknown')})")
    
    findings = {}

    # Step 2: Run Modules
    print("\n[+] Scanning for SUID/SGID Binaries...")
    findings['suid'] = modules.suid.run()

    print("[+] Scanning for Weak Permissions...")
    findings['permissions'] = modules.permissions.run()

    print("[+] Scanning for Misconfigured Services...")
    findings['services'] = modules.services.run()

    print("[+] Scanning for Cron Vulnerabilities...")
    findings['cron'] = modules.cron.run()

    print("[+] Scanning for Kernel Exploits...")
    findings['kernel'] = modules.kernel.run()

    # Step 3: Report
    print("\n[+] Generating Report...")
    utils.report.generate(sys_info, findings)
    print("[+] Done. Report saved to reports/scan_report.txt")

if __name__ == "__main__":
    main()
