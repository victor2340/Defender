import subprocess
import time

THRESHOLD = 5       # fails before the alarm goes off
CHECK_EVERY = 5     # seconds between checks

print("Live login monitor started. Press Ctrl+C to stop.")

while True:
    # 1. Ask the journal for the latest SSH lines (like typing journalctl ourselves)
    result = subprocess.run(
        ["journalctl", "_COMM=sshd-session", "-n", "200", "--no-pager"],
        capture_output=True, text=True
    )

    # 2. Count failures per IP - same logic as monitor.py
    counts = {}
    for line in result.stdout.splitlines():
        if "Failed password" in line:
            ip = line.split(" from ")[1].split()[0]
            counts[ip] = counts.get(ip, 0) + 1

    # 3. Report
    print(f"--- check at {time.strftime('%H:%M:%S')} ---")
    if not counts:
        print("no failed logins seen")
    for ip, n in counts.items():
        if n >= THRESHOLD:
            print(f"⚠️ ALERT: {ip} has {n} failed logins - possible brute-force!")
        else:
            print(f"ok: {ip} has {n} failed logins")

    # 4. Rest, then go again
    time.sleep(CHECK_EVERY)
