import subprocess
import time
from collections import defaultdict

THRESHOLD = 30  # Number of concurrent connections per IP considered suspicious
PORT = "80"     # Apache port

def get_connection_counts():
    result = subprocess.run(
        ["netstat", "-tn"],
        capture_output=True,
        text=True
    )
    ip_counts = defaultdict(int)

    for line in result.stdout.splitlines():
        if f":{PORT}" in line and "ESTABLISHED" in line:
            parts = line.split()
            if len(parts) >= 5:
                src_ip = parts[4].split(':')[0]
                ip_counts[src_ip] += 1

    return ip_counts
def monitor():
    while True:
        counts = get_connection_counts()
        for ip, count in counts.items():
            if count > THRESHOLD:
                print(f"[!] Potential DoS attack detected from {ip} with {count} connections.")
        time.sleep(5)

if _name_ == "_main_":
    monitor()