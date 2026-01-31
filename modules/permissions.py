import os
import stat

def run():
    findings = []
    
    # 1. Critical File Permissions
    critical_files = [
        "/etc/passwd", "/etc/shadow", "/etc/sudoers", "/root"
    ]
    
    for path in critical_files:
        if os.path.exists(path):
            try:
                st = os.stat(path)
                if st.st_mode & stat.S_IWOTH:
                    findings.append(f"[CRITICAL] {path} is world-writable!")
                if path == "/etc/shadow" and (st.st_mode & stat.S_IROTH):
                     findings.append(f"[CRITICAL] {path} is world-readable!")
            except Exception:
                pass

    # 2. World-Writable Files
    # Limited scan to key directories to ensure speed/safety
    scan_roots = ["/etc", "/home", "/var/www", "/usr/local/bin"]
    
    for root_dir in scan_roots:
        if not os.path.exists(root_dir): continue
        
        for root, dirs, files in os.walk(root_dir):
            for name in files:
                filepath = os.path.join(root, name)
                try:
                    st = os.stat(filepath)
                    if not os.path.islink(filepath) and (st.st_mode & stat.S_IWOTH):
                        findings.append(f"[WARNING] World-writable file: {filepath}")
                except Exception:
                    pass
                    
    return findings
