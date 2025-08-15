import subprocess
import time
from collections import defaultdict

THRESHOLD = 30  # Adjust this threshold as needed
PORT = "80"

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
def block_ip(ip):
    subprocess.run(["iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"], stdout=subprocess.DEVNULL, stderr=subpro>

def monitor_and_prevent():
    while True:
        counts = get_connection_counts()
        for ip, count in counts.items():
            if count > THRESHOLD:
                block_ip(ip)
        time.sleep(5)

if _name_ == "_main_":
    monitor_and_prevent()