import socket

# Target for scanning
target = "google.com"
# Common ports: 80 (HTTP), 443 (HTTPS)
ports = [80, 443]

print(f"Analyzing security for {target}...")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2)
    result = s.connect_ex((target, port))
    
    if result == 0:
        print(f"Port {port}: OPEN")
    else:
        print(f"Port {port}: CLOSED")
    s.close()

print("Analysis finished.")
