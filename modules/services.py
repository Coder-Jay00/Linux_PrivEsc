import os
import glob
import subprocess

def run():
    findings = []
    
    # 1. Writable Systemd Service Files
    service_paths = ["/etc/systemd/system/*.service", "/lib/systemd/system/*.service"]
    for pattern in service_paths:
        for service_file in glob.glob(pattern):
            if os.access(service_file, os.W_OK):
                findings.append(f"[VULNERABLE] Writable service file: {service_file}")

    # 2. Check sudo -l for NOPASSWD
    try:
        # non-interactive
        res = subprocess.run("sudo -l -n", shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if res.returncode == 0:
            findings.append(f"[INFO] 'sudo -l' output (NOPASSWD checks):\n{res.stdout.strip()}")
    except Exception:
        pass
        
    return findings
