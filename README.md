# 🛡️ DoS Attack Detection & Prevention

A cybersecurity proof-of-concept project to **detect** and **prevent** SYN flood DoS attacks.  
This was implemented and tested in **Kali Linux** (VMware) using Python scripts combined with system tools such as **Wireshark**, **htop**, and network traffic monitoring for TCP and HTTP.

---

## 📂 Project Structure
| File/Folders     | Description |
|------------------|-------------|
| `detection.py`   | Monitors active TCP connections on a specified port and flags IPs exceeding a threshold (potential DoS attackers). |
| `prevention.py`  | Extends detection by automatically blocking suspicious IPs via `iptables`. |
| `media/demo.mp4` | Video demonstration of the detection and prevention in action. |

---

## 🛠 Tools & Technologies Used
- **Python 3** – Core logic for detection & prevention scripts.
- **Wireshark** – Deep packet inspection to analyze suspicious traffic.
- **htop** – Real-time process and system resource monitoring.
- **netstat** – Active network connection monitoring.
- **iptables** – Blocking malicious IP addresses.
- **TCP/HTTP Traffic Analysis** – Monitored for anomalies during simulation.

---

## ⚙ How It Works
1. **Detection Phase**  
   - The Python script uses `netstat` to fetch active connections.
   - If an IP exceeds the configured threshold of concurrent connections, it’s flagged as suspicious.
   - TCP/HTTP traffic patterns are observed using Wireshark.

2. **Prevention Phase**  
   - The prevention script (`prevention.py`) automatically adds the malicious IP to `iptables` DROP rules.
   - This blocks further packets from the attacker.

3. **Monitoring Tools**  
   - `Wireshark` for traffic capture and inspection.
   - `htop` for CPU/memory usage spikes during attack.
   - Manual review of TCP/HTTP packet flow.

---
