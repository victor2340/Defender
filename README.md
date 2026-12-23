
Practice scripts I wrote while learning security. Everything here was built and tested in my own VM lab (Kali + Metasploitable on an isolated network), not against real systems.

- `scanner.py` - basic port scanner
- `monitor.py` - counts failed SSH logins per IP from a log file and alerts past a threshold
- `live_monitor.py` - same thing but watches the journal live
- `blocker.py` - blocks brute-forcing IPs with iptables (basically a mini fail2ban)

Here's blocker.py catching a brute-force attempt in my lab and blocking the IP:

![blocker.py blocking an attacker](screenshot.png)

The monitor and blocker need sudo. Only run these on machines you own.
