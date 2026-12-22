import subprocess, time

THRESHOLD   = 5                    # fails before we block
CHECK_EVERY = 5                    # seconds between checks
SAFE_LIST   = {"127.0.0.1"}        # IPs we will NEVER block (us!)

blocked = set()                    # IPs we've already blocked - our memory

print("Auto-blocker started. Press Ctrl+C to stop.")
print(f"Safe-list (never blocked): {SAFE_LIST}")

while True:
    # 1. Fetch the latest SSH failures from the journal
    result = subprocess.run(
        ["journalctl", "_COMM=sshd-session", "-n", "200", "--no-pager"],
        capture_output=True, text=True)

    # 2. Count failures per IP
    counts = {}
    for line in result.stdout.splitlines():
        if "Failed password" in line:
            ip = line.split(" from ")[1].split()[0]
            counts[ip] = counts.get(ip, 0) + 1

    # 3. Decide + act
    print(f"--- check at {time.strftime('%H:%M:%S')} ---")
    for ip, n in counts.items():
        if ip in SAFE_LIST:
            continue                                  # skip our own IPs
        if n >= THRESHOLD and ip not in blocked:
            print(f"BLOCKING {ip} ({n} failed logins)")
            subprocess.run(["iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"])
            blocked.add(ip)                           # remember it
        elif ip in blocked:
            print(f"already blocked: {ip}")
        else:
            print(f"watching: {ip} ({n} fails, under {THRESHOLD})")

    time.sleep(CHECK_EVERY)
