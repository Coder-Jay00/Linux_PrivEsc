import platform

def run():
    findings = []
    kernel_version = platform.release()
    
    # Simplified version check logic for demonstration
    # In a real tool, this would parse versions more robustly (e.g. using packaging.version)
    
    if "kali" in kernel_version:
         findings.append(f"[INFO] Kali Linux kernel detected ({kernel_version}). Manual CVE verification recommended.")

    # Dirty Pipe Demo (5.8 <= version < 5.16.11)
    if "5.8" in kernel_version or "5.10" in kernel_version or "5.15" in kernel_version:
        findings.append(f"[HIGH] Kernel {kernel_version} potentially vulnerable to Dirty Pipe (CVE-2022-0847).")
        
    # Dirty Cow Demo (2.6.22 < version < 4.8.3)
    if kernel_version.startswith("2.6") or kernel_version.startswith("3."):
        findings.append(f"[HIGH] Old kernel {kernel_version} detected. Vulnerable to Dirty Cow (CVE-2016-5195).")

    return findings
