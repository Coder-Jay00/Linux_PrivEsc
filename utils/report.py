import os
import datetime

def generate(sys_info, findings):
    report_content = []
    report_content.append("==================================================")
    report_content.append("   Linux Privilege Escalation Automation Toolkit  ")
    report_content.append("==================================================")
    report_content.append(f"Date: {datetime.datetime.now()}")
    report_content.append(f"System: {sys_info.get('os', 'Unknown')}")
    report_content.append(f"User: {sys_info.get('user', 'Unknown')} (uid={sys_info.get('uid', 'Unknown')})")
    report_content.append("==================================================\n")

    for section, items in findings.items():
        report_content.append(f"\n[+] {section.upper()} Findings:")
        if not items:
            report_content.append("    No high-risk vulnerabilities found.")
        else:
            for item in items:
                report_content.append(f"    - {item}")

    os.makedirs("reports", exist_ok=True)
    with open("reports/scan_report.txt", "w") as f:
        f.write("\n".join(report_content))
