import subprocess
import os
import config

def run():
    findings = []
    # Search for files with SUID (4000) or SGID (2000) bits
    # We restrict search paths to avoid scanning the entire disk in this demo environment
    search_paths = ["/usr/bin", "/usr/sbin", "/bin", "/sbin", "/usr/local/bin"]
    
    found_binaries = []

    for path in search_paths:
        if not os.path.exists(path):
            continue
        
        # find is the standard tool for this
        cmd = f"find {path} -perm -4000 -type f 2>/dev/null"
        try:
            result = subprocess.run(cmd, shell=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
            if result.stdout:
                found_binaries.extend(result.stdout.strip().split('\n'))
        except Exception as e:
            findings.append(f"[ERROR] Failed to scan {path}: {str(e)}")

    for binary_path in found_binaries:
        if not binary_path: continue
        binary_name = os.path.basename(binary_path)
        
        if binary_name in config.GTFOBINS:
            findings.append(f"[VULNERABLE] {binary_path} is a known GTFOBin! Potential privilege escalation vector.")
        
    if not findings and found_binaries:
        findings.append(f"[INFO] Found {len(found_binaries)} SUID binaries, but none matched known high-risk GTFOBins.")
        
    return findings
