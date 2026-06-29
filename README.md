🔐 SSH Brute Force Detector

    Lightweight, cross-platform SSH brute force detection tool - Works on Linux, Windows, and macOS in a single file!
    📋 Table of Contents

    Features | Quick Start | Installation | Usage | Command Line Options | Examples |  Platform Support | Reports | FAQ | Contributing | License

✨ Features

    ✅ Cross-platform - Works on Linux, Windows, macOS

    ✅ Single file - No installation, just download and run

    ✅ Zero dependencies - Uses Python standard library only

    ✅ Auto-detection - Finds SSH logs automatically

    ✅ Real-time monitoring - Detects attacks as they happen

    ✅ Auto-blocking - Blocks attackers via firewall (iptables/Windows Firewall)

    ✅ JSON reports - Structured incident reports for SIEM integration

    ✅ Test mode - Test with sample logs before production use

    ✅ Customizable - Configurable threshold, time window, whitelist

    ✅ Lightweight - Minimal resource usage

🚀 Quick Start

bash
# Clone the repository
git clone https://github.com/Hari0127/ssh-brute-force-detector.git
cd ssh-brute-force-detector

# Test with sample logs
python detector.py --test

# Monitor real SSH logs
python detector.py

# Enable auto-blocking (Linux: requires sudo, Windows: requires admin)
sudo python detector.py --block  # Linux
python detector.py --block        # Windows (run as Administrator)

📦 Installation
Option 1: Clone from GitHub

bash
git clone https://github.com/Hari0127/ssh-brute-force-detector.git
cd ssh-brute-force-detector

Option 2: Download Single File

bash
# Linux/macOS
wget https://raw.githubusercontent.com/Hari0127/ssh-brute-force-detector/main/detector.py
chmod +x detector.py

# Windows
# Download detector.py directly from GitHub

Option 3: Install via pip (coming soon)
bash

pip install ssh-brute-detector

Requirements

    Python 3.6 or higher

    No external dependencies! 🎉

Verify Installation
bash

python detector.py --version

🎯 Usage
Basic Usage
bash

### Show help
python detector.py --help

### Test mode with sample logs
python detector.py --test

### Monitor real SSH logs (auto-detects OS and log location)
python detector.py

### Monitor with custom threshold
python detector.py --threshold 3 --window 60

### Enable auto-blocking
python detector.py --block

### Use custom log file
python detector.py --logfile /var/log/auth.log

### Whitelist specific IPs
python detector.py --whitelist 192.168.1.1 10.0.0.1 172.16.0.1

### Combine options
sudo python detector.py --threshold 3 --window 60 --block --whitelist 192.168.1.1

Common Scenarios
1. Testing the Tool
bash

### Test with sample logs
python detector.py --test

### Test with custom threshold
python detector.py --test --threshold 3

### Test with custom sample log
python detector.py --test --logfile my_sample.log

2. Production Monitoring (Linux)
bash

### Basic monitoring (alerts only)
python detector.py

### Monitoring with auto-blocking
sudo python detector.py --block

### Monitoring with custom settings
sudo python detector.py --threshold 3 --window 60 --block

### Run in background
nohup sudo python detector.py --block > detector.log 2>&1 &

3. Production Monitoring (Windows)
powershell

### Basic monitoring (run as Administrator)
python detector.py

### Monitoring with auto-blocking (run as Administrator)
python detector.py --block

### Run in background (using PowerShell)
Start-Job -ScriptBlock { python detector.py --block }

4. Monitoring Multiple Servers
bash

### Via SSH
ssh user@server1 'sudo python detector.py --block'
ssh user@server2 'sudo python detector.py --block'

### Using tmux/screen
tmux new-session -s ssh-monitor
sudo python detector.py --block
### Ctrl+B, D to detach

📖 Command Line Options
Option	Description	Default
--test	Run against sample log file	-
--threshold N	Failed attempts before alert	5
--window N	Time window in seconds	300 (5 min)
--block	Enable auto-blocking	Disabled
--logfile PATH	Custom log file path	Auto-detect
--whitelist IP1 IP2	Whitelisted IPs	127.0.0.1, ::1
--version	Show version	-
--help	Show help message	-
💡 Examples
Example 1: Test Mode Output
bash

$ python detector.py --test

╔═══════════════════════════════════════════╗
║   🔐 SSH Brute Force Detector v1.0       ║
║   Lightweight • Cross-Platform • Easy     ║
╚═══════════════════════════════════════════╝

[*] TEST MODE - Scanning: test_logs/sample_auth.log
[*] Threshold: 5 in 300s
[*] OS: Linux

============================================================
[ALERT] SSH BRUTE FORCE DETECTED
============================================================
IP              : 192.168.1.50
Attempts        : 5 (threshold: 5)
Time Window     : 300s
Detected        : 2026-06-28 01:23:45
OS              : Linux
============================================================

[✓] Report saved: reports/incident_192_168_1_50_2026-06-28_01-23-45.json

[*] Scan complete:
    - Total attempts: 11
    - Alerts triggered: 2
    - Blocked IPs: 192.168.1.50, 10.0.0.99

Example 2: Real-Time Monitoring
bash

$ sudo python detector.py --threshold 3 --window 60 --block

╔═══════════════════════════════════════════╗
║   🔐 SSH Brute Force Detector v1.0        ║
║   Lightweight • Cross-Platform • Easy     ║
╚═══════════════════════════════════════════╝

[*] OS detected: Linux
[*] Auto-detected log: /var/log/auth.log
[*] Starting SSH Brute Force Monitor
[*] OS: Linux
[*] Log file: /var/log/auth.log
[*] Threshold: 3 in 60s
[*] Auto-block: ON
[*] Press Ctrl+C to stop

============================================================
[ALERT] SSH BRUTE FORCE DETECTED
============================================================
IP              : 203.0.113.45
Attempts        : 3 (threshold: 3)
Time Window     : 60s
Detected        : 2026-06-28 02:15:30
OS              : Linux
============================================================

[✓] Report saved: reports/incident_203_0_113_45_2026-06-28_02-15-30.json
[✓] Blocked: 203.0.113.45 (iptables)

Example 3: Windows Output
powershell

PS C:\> python detector.py --block

╔═══════════════════════════════════════════╗
║   🔐 SSH Brute Force Detector v1.0        ║
║   Lightweight • Cross-Platform • Easy     ║
╚═══════════════════════════════════════════╝

[*] OS detected: Windows
[*] Starting SSH Brute Force Monitor
[*] OS: Windows
[*] Log file: C:/ProgramData/ssh/logs/sshd.log
[*] Threshold: 5 in 300s
[*] Auto-block: ON
[*] Press Ctrl+C to stop

[!] Log file not found: C:/ProgramData/ssh/logs/sshd.log
[*] Monitoring Windows Event Log (Security)

============================================================
[ALERT] SSH BRUTE FORCE DETECTED
============================================================
IP              : 192.168.1.100
Attempts        : 5 (threshold: 5)
Time Window     : 300s
Detected        : 2026-06-28 02:20:15
OS              : Windows
============================================================

[✓] Report saved: reports/incident_192_168_1_100_2026-06-28_02-20-15.json
[✓] Blocked: 192.168.1.100 (Windows Firewall)

🖥️ Platform Support
Feature	        Linux	              Windows	             macOS
Log Source	/var/log/auth.log	Event Log (Security)	/var/log/secure
Real-time	✅ (file tail)	    ✅ (polling)	           ✅ (file tail)
Auto-block	✅ (iptables)	    ✅ (Firewall)	           ❌
Test Mode	✅	                ✅                      	✅
Reports	    ✅	                ✅                         ✅
Whitelist	✅                 ✅	                        ✅
Custom Log	✅	                ✅                         	✅

OS-Specific Requirements
Linux
    Python 3.6+

    iptables for auto-blocking (requires sudo)

    SSH logs in /var/log/auth.log or /var/log/secure

Windows
    Python 3.6+

    Administrator privileges for auto-blocking

    OpenSSH Server (optional, Event Log works without it)

    PowerShell (for Event Log access)

macOS
    Python 3.6+

    SSH logs in /var/log/secure

    Auto-blocking not supported (will show warning)

📊 Reports
JSON Reports

All incidents are saved as JSON in the reports/ directory:
json

{
  "timestamp": "2026-06-28 01:23:45",
  "source_ip": "192.168.1.50",
  "failed_attempts": 5,
  "threshold": 5,
  "time_window": 300,
  "os": "Linux",
  "blocked": true,
  "status": "OPEN"
}

Incident Log

A plain text log file reports/incidents.log is also maintained:
text

[2026-06-28 01:23:45] ALERT | IP: 192.168.1.50 | Attempts: 5
[2026-06-28 02:15:30] ALERT | IP: 203.0.113.45 | Attempts: 3

Report Structure
Field	Description
timestamp	Detection timestamp
source_ip	Attacking IP address
failed_attempts	Number of failed attempts
threshold	Current threshold setting
time_window	Current time window setting
os	Operating system detected
blocked	Whether IP was blocked
status	Incident status (OPEN/CLOSED)
🔧 Advanced Usage
Custom Log Paths
bash

# Linux custom log
python detector.py --logfile /custom/path/auth.log

# Windows custom log
python detector.py --logfile "C:/custom/ssh.log"

Whitelisting IPs and Subnets
bash

# Single IP
python detector.py --whitelist 192.168.1.1

# Multiple IPs
python detector.py --whitelist 192.168.1.1 10.0.0.1 172.16.0.1

# With other options
sudo python detector.py --threshold 3 --whitelist 192.168.1.1 10.0.0.1

Running as a Service
Linux (systemd)

Create /etc/systemd/system/ssh-detector.service:
ini

[Unit]
Description=SSH Brute Force Detector
After=network.target sshd.service

[Service]
Type=simple
User=root
ExecStart=/usr/bin/python3 /opt/ssh-detector/detector.py --block
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target

Enable and start:
bash

sudo systemctl enable ssh-detector.service
sudo systemctl start ssh-detector.service

Windows (Task Scheduler)
powershell

$action = New-ScheduledTaskAction -Execute "python.exe" -Argument "C:\ssh-detector\detector.py --block"
$trigger = New-ScheduledTaskTrigger -AtStartup
$principal = New-ScheduledTaskPrincipal -UserId "SYSTEM" -LogonType ServiceAccount
Register-ScheduledTask -TaskName "SSHDetector" -Action $action -Trigger $trigger -Principal $principal

Integration with SIEM

The JSON reports can be ingested by SIEM tools like Splunk, ELK, or Graylog:
bash

# Forward reports to SIEM
tail -f reports/incidents.log | nc siem-server 514

# Or use filebeat
filebeat -e -c filebeat.yml

❓ FAQ
Q: Does this work without SSH server installed?

A: Yes! Test mode works with sample logs. For real monitoring, you need SSH logs (OpenSSH server logs or Windows Event Log).
Q: Can I use this on Windows without OpenSSH?

A: Yes! It monitors Windows Event Log (Security) which logs all authentication attempts, including SSH.
Q: Do I need to install any dependencies?

A: No! This uses only Python standard library. No external packages needed.
Q: How do I stop the detector?

A: Press Ctrl+C to stop gracefully. It will display statistics before exiting.
Q: Does auto-blocking work on all systems?

A: Auto-blocking works on Linux (iptables) and Windows (Firewall). It's not supported on macOS.
Q: Can I whitelist IPs in bulk?

A: Yes, use --whitelist IP1 IP2 IP3 ... or edit the whitelist in the code.
Q: How do I test without real attacks?

A: Use --test mode with sample logs. You can also create your own sample logs.
Q: Where are the reports saved?

A: In the reports/ directory as JSON files and a plain text log.
Q: Can I run this as a background service?

A: Yes! See the Running as a Service section above.
Q: What Python version is required?

A: Python 3.6 or higher.
🤝 Contributing

Contributions are welcome! Here's how you can help:

    Report bugs - Open an issue

    Suggest features - Open an issue

    Submit PRs - Fork and submit a pull request

    Documentation - Improve README or add examples

    Testing - Test on different platforms

Development Setup
bash

### Clone the repo
git clone https://github.com/Hari0127/ssh-brute-force-detector.git
cd ssh-brute-force-detector

### Create sample logs for testing
python detector.py --test  # Creates test_logs/sample_auth.log

### Run tests
python detector.py --test --threshold 3

Code Style

    Follow PEP 8

    Keep it single file (or minimal files)

    No external dependencies

    Cross-platform compatible

📄 License

MIT License - see LICENSE file for details.
⭐ Support

If you find this tool useful, please give it a ⭐ on GitHub!

    GitHub: github.com/yourusername/ssh-brute-force-detector

    Issues: github.com/yourusername/ssh-brute-force-detector/issues

    Email: your-email@example.com

📝 Quick Reference Card
bash

### Basic Commands
python detector.py --help              # Show help
python detector.py --version           # Show version
python detector.py --test              # Test mode
python detector.py                     # Monitor mode

### Custom Settings
python detector.py --threshold 3       # Alert after 3 attempts
python detector.py --window 60         # Check last 60 seconds
python detector.py --block             # Enable auto-blocking
python detector.py --logfile /custom/path/auth.log

### Combined
sudo python detector.py --threshold 3 --window 60 --block --whitelist 192.168.1.1

### Background
nohup sudo python detector.py --block > detector.log 2>&1 &

Made with ❤️ for the security community

Keep your servers safe from SSH brute force attacks! 🔐
