import socket
import sys
from threading import Thread
from datetime import datetime

def check_port(ip, port, results):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((ip, port))
        if result == 0:
            found = f"[+] Port {port}: OPEN"
            print(found)
            results.append(found)
        sock.close()
    except Exception:
        pass

def main():
    if len(sys.argv) < 2:
        print("Usage: python scanner.py <target_ip>")
        return

    target = sys.argv[1]
    ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 443, 445, 3306, 3389]
    open_ports = []

    print(f"[*] Starting scan on: {target}")
    print(f"[*] Time started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    threads = []
    for port in ports:
        t = Thread(target=check_port, args=(target, port, open_ports))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    # Saving results to a file
    with open("scan_report.txt", "w") as f:
        f.write(f"Scan Report for {target}\n")
        f.write(f"Date: {datetime.now()}\n")
        f.write("-" * 30 + "\n")
        if open_ports:
            for item in open_ports:
                f.write(item + "\n")
        else:
            f.write("No open ports found.\n")
    
    print("[*] Scan completed. Results saved to scan_report.txt")

if __name__ == "__main__":
    main()

