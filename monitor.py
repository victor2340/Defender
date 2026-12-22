
counts = {}

with open("/home/kali/authsample.txt") as f:
    for line in f:
        if "Failed password" in line:
            ip = line.split(" from ")[1].split()[0]
            counts[ip] = counts.get(ip, 0) + 1

for ip, n in counts.items():
    if n >= 5:
        print(f"⚠️ ALERT: {ip} has {n} failed logins - possible brute-force!")
    else:
        print(f"ok: {ip} has {n} failed logins")

