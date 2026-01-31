import os

def run():
    findings = []
    
    cron_files = ["/etc/crontab"]
    if os.path.exists("/etc/cron.d"):
        for f in os.listdir("/etc/cron.d"):
            cron_files.append(os.path.join("/etc/cron.d", f))
            
    for cron_file in cron_files:
        if not os.path.exists(cron_file): continue
        
        try:
            with open(cron_file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#"): continue
                    
                    # Parse cron line
                    parts = line.split()
                    if len(parts) >= 6:
                        # Command is usually from the 6th field onwards (for system crontabs with user field)
                        cmd_parts = parts[5:]
                        
                        for part in cmd_parts:
                            if part.startswith("/"):
                                if os.path.exists(part) and os.access(part, os.W_OK):
                                    findings.append(f"[CRITICAL] Writable script in cron ({cron_file}): {part}")
        except Exception:
            pass
            
    return findings
