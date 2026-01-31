# config.py

# List of binaries known to be dangerous if SUID (GTFOBins subset)
GTFOBINS = [
    "awk", "base64", "bash", "cat", "chmod", "chown", "cp", "csh", "curl", "cut",
    "dash", "date", "dd", "diff", "dmsetup", "docker", "emacs", "env", "expand",
    "expect", "find", "flock", "fmt", "fold", "gdb", "gimp", "git", "grep", "head",
    "htul", "ionice", "ip", "java", "jq", "ksh", "ld.so", "less", "ln", "lua",
    "make", "man", "more", "mv", "mysql", "nano", "nc", "netcat", "nice", "nl",
    "node", "od", "openssl", "perl", "pg", "php", "pic", "pico", "python", "readelf",
    "ruby", "run-parts", "rvim", "sed", "setarch", "sh", "shuf", "socat", "sort",
    "sqlite3", "ssh", "start-stop-daemon", "stdbuf", "strace", "tail", "tar",
    "taskset", "tclsh", "tee", "tftp", "time", "timeout", "ul", "unexpand", "uniq",
    "unshare", "vi", "vim", "watch", "wget", "xargs", "xxd", "zip", "zsh"
]
