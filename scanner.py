import socket

target = "192.168.111.128"
ports  = [21, 22, 23, 80, 445, 3306, 6667]

for port in ports:
    s = socket.socket()
    s.settimeout(1)
    if s.connect_ex((target, port)) == 0:
        print(f"Port {port} is OPEN")
    s.close()
