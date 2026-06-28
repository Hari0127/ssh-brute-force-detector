#!/usr/bin/env python3
"""
SSH Brute Force Detector v1.0
Single file - just copy and run!
"""

import re
import time
import sys
import os
import json
import argparse
import platform
from datetime import datetime
from collections import defaultdict

VERSION = "1.0"

class SSHDetector:
    def __init__(self, threshold=5, window=300, whitelist=None, auto_block=False):
        self.threshold = threshold
        self.window = window
        self.whitelist = whitelist or ["127.0.0.1", "::1"]
        self.auto_block = auto_block
        self.failed_attempts = defaultdict(list)
        self.blocked = set()
        self.total_attempts = 0
        self.total_alerts = 0
        self.os_type = platform.system()
        
        # Patterns for Linux
        self.linux_patterns = [
            re.compile(r"Failed password for .+ from (\d+\.\d+\.\d+\.\d+)"),
            re.compile(r"Failed password for invalid user .+ from (\d+\.\d+\.\d+\.\d+)"),
            re.compile(r"Invalid user .+ from (\d+\.\d+\.\d+\.\d+)"),
        ]
        
        # Patterns for Windows
        self.win_patterns = [
            re.compile(r"Source Network Address:\s+(\d+\.\d+\.\d+\.\d+)"),
            re.compile(r"IP Address:\s+(\d+\.\d+\.\d+\.\d+)"),
        ]
    
    def extract_ip(self, line):
        """Extract IP from log line"""
        patterns = self.win_patterns if self.os_type == "Windows" else self.linux_patterns
        for pattern in patterns:
            match = pattern.search(line)
            if match:
                return match.group(1)
        return None
    
    def process_attempt(self, ip):
        """Process a failed login attempt"""
        if not ip or ip in self.whitelist or ip in self.blocked:
            return
        
        self.failed_attempts[ip].append(time.time())
        self.total_attempts += 1
        
        # Clean old attempts
        now = time.time()
        self.failed_attempts[ip] = [
            t for t in self.failed_attempts[ip]
            if now - t < self.window
        ]
        
        count = len(self.failed_attempts[ip])
        
        if count >= self.threshold and ip not in self.blocked:
            self.trigger_alert(ip, count)
    
    def trigger_alert(self, ip, count):
        """Trigger alert when threshold is crossed"""
        self.blocked.add(ip)
        self.total_alerts += 1
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Print alert
        self.print_alert(ip, count, timestamp)
        
        # Save report
        self.save_report(ip, count, timestamp)
        
        # Auto-block
        if self.auto_block:
            self.block_ip(ip)
    
    def print_alert(self, ip, count, timestamp):
        """Print alert"""
        print(f"""
{'='*60}
[ALERT] SSH BRUTE FORCE DETECTED
{'='*60}
IP              : {ip}
Attempts        : {count} (threshold: {self.threshold})
Time Window     : {self.window}s
Detected        : {timestamp}
OS              : {self.os_type}
{'='*60}
""")
    
    def save_report(self, ip, count, timestamp):
        """Save JSON report"""
        os.makedirs("reports", exist_ok=True)
        report = {
            "timestamp": timestamp,
            "source_ip": ip,
            "failed_attempts": count,
            "threshold": self.threshold,
            "time_window": self.window,
            "os": self.os_type,
            "blocked": self.auto_block,
            "status": "OPEN"
        }
        
        filename = f"reports/incident_{ip.replace('.','_')}_{timestamp.replace(' ','_').replace(':','-')}.json"
        with open(filename, "w") as f:
            json.dump(report, f, indent=2)
        
        print(f"[✓] Report saved: {filename}")
    
    def block_ip(self, ip):
        """Block IP using system firewall"""
        if self.os_type == "Linux":
            try:
                import subprocess
                subprocess.run(["sudo", "iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"], 
                             check=True, capture_output=True)
                print(f"[✓] Blocked: {ip} (iptables)")
                return True
            except Exception as e:
                print(f"[!] Failed to block {ip}: {e}")
                return False
        
        elif self.os_type == "Windows":
            try:
                import subprocess
                rule_name = f"Block_SSH_{ip.replace('.','_')}"
                cmd = f'netsh advfirewall firewall add rule name="{rule_name}" dir=in action=block remoteip={ip}'
                subprocess.run(cmd, shell=True, check=True, capture_output=True)
                print(f"[✓] Blocked: {ip} (Windows Firewall)")
                return True
            except Exception as e:
                print(f"[!] Failed to block {ip}: {e}")
                return False
        else:
            print(f"[!] Auto-block not supported on {self.os_type}")
            return False
    
    def run_test(self, logfile):
        """Test mode"""
        print(f"[*] TEST MODE - Scanning: {logfile}")
        print(f"[*] Threshold: {self.threshold} in {self.window}s")
        print(f"[*] OS: {self.os_type}\n")
        
        if not os.path.exists(logfile):
            print(f"[!] File not found: {logfile}")
            print("[*] Creating sample log file...")
            self.create_sample_log(logfile)
        
        try:
            with open(logfile, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    ip = self.extract_ip(line)
                    if ip:
                        self.process_attempt(ip)
            
            print(f"\n[*] Scan complete:")
            print(f"    - Total attempts: {self.total_attempts}")
            print(f"    - Alerts triggered: {self.total_alerts}")
            if self.blocked:
                print(f"    - Blocked IPs: {', '.join(self.blocked)}")
        except Exception as e:
            print(f"[!] Error: {e}")
    
    def run_monitor(self, logfile):
        """Real-time monitoring"""
        print(f"[*] Starting SSH Brute Force Monitor")
        print(f"[*] OS: {self.os_type}")
        print(f"[*] Log file: {logfile}")
        print(f"[*] Threshold: {self.threshold} in {self.window}s")
        print(f"[*] Auto-block: {'ON' if self.auto_block else 'OFF'}")
        print("[*] Press Ctrl+C to stop\n")
        
        if self.os_type == "Windows":
            self.monitor_windows()
        else:
            self.monitor_linux(logfile)
    
    def monitor_windows(self):
        """Monitor Windows Event Log"""
        import subprocess
        
        print("[*] Monitoring Windows Event Log")
        while True:
            try:
                ps_command = f'''
                $time = (Get-Date).AddSeconds(-{self.window})
                Get-WinEvent -LogName Security -FilterXPath "*[System[EventID=4625]]" -MaxEvents 100 | 
                Where-Object {{ $_.TimeCreated -gt $time -and ($_.Message -like "*ssh*" -or $_.Message -like "*SSH*") }} |
                ForEach-Object {{
                    $ip = $_.Properties[18].Value
                    if ($ip) {{ $ip }}
                }}
                '''
                
                result = subprocess.run(
                    ['powershell', '-Command', ps_command],
                    capture_output=True, text=True, timeout=10
                )
                
                for line in result.stdout.strip().split('\n'):
                    if line.strip():
                        ip_match = re.search(r'\d+\.\d+\.\d+\.\d+', line)
                        if ip_match:
                            self.process_attempt(ip_match.group())
                
                time.sleep(30)
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"[!] Error: {e}")
                time.sleep(60)
    
    def monitor_linux(self, logfile):
        """Monitor Linux log file"""
        try:
            with open(logfile, 'r', encoding='utf-8', errors='ignore') as f:
                f.seek(0, 2)
                while True:
                    line = f.readline()
                    if line:
                        ip = self.extract_ip(line)
                        if ip:
                            self.process_attempt(ip)
                    else:
                        time.sleep(0.1)
        except KeyboardInterrupt:
            pass
        except Exception as e:
            print(f"[!] Error: {e}")
    
    def create_sample_log(self, filepath):
        """Create sample log"""
        os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)
        sample_data = """Jun 26 10:00:01 server sshd[1001]: Failed password for root from 192.168.1.50 port 22 ssh2
Jun 26 10:00:02 server sshd[1002]: Failed password for root from 192.168.1.50 port 22 ssh2
Jun 26 10:00:03 server sshd[1003]: Failed password for root from 192.168.1.50 port 22 ssh2
Jun 26 10:00:04 server sshd[1004]: Failed password for root from 192.168.1.50 port 22 ssh2
Jun 26 10:00:05 server sshd[1005]: Failed password for root from 192.168.1.50 port 22 ssh2
Jun 26 10:00:06 server sshd[1006]: Failed password for admin from 10.0.0.99 port 22 ssh2
Jun 26 10:00:07 server sshd[1007]: Invalid user test from 10.0.0.99 port 22
Jun 26 10:00:08 server sshd[1008]: Invalid user test from 10.0.0.99 port 22
Jun 26 10:00:09 server sshd[1009]: Invalid user test from 10.0.0.99 port 22
Jun 26 10:00:10 server sshd[1010]: Invalid user test from 10.0.0.99 port 22
Jun 26 10:00:11 server sshd[1011]: Invalid user test from 10.0.0.99 port 22
"""
        with open(filepath, 'w') as f:
            f.write(sample_data)
        print(f"[✓] Sample log created: {filepath}")
    
    def print_stats(self):
        """Print statistics"""
        print(f"""
{'='*40}
📊 STATISTICS
{'='*40}
Total Attempts  : {self.total_attempts}
Total Alerts    : {self.total_alerts}
Blocked IPs     : {len(self.blocked)}
OS              : {self.os_type}
{'='*40}
""")

def find_log_file():
    """Auto-detect log file"""
    linux_paths = ["/var/log/auth.log", "/var/log/secure"]
    for path in linux_paths:
        if os.path.exists(path):
            return path
    
    win_paths = ["C:/ProgramData/ssh/logs/sshd.log"]
    for path in win_paths:
        if os.path.exists(path):
            return path
    
    return None

def print_banner():
    """Print banner"""
    print(f"""
╔═══════════════════════════════════════════╗
║   🔐 SSH Brute Force Detector v{VERSION}      ║
║   Lightweight • Cross-Platform • Easy      ║
╚═══════════════════════════════════════════╝
""")

def main():
    parser = argparse.ArgumentParser(
        description=f"SSH Brute Force Detector v{VERSION}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python detector.py --test
  python detector.py --threshold 3 --window 60 --block
  python detector.py --logfile /var/log/auth.log
"""
    )
    
    parser.add_argument('--test', action='store_true', help='Run against sample log')
    parser.add_argument('--threshold', type=int, default=5, help='Failed attempts before alert (default: 5)')
    parser.add_argument('--window', type=int, default=300, help='Time window in seconds (default: 300)')
    parser.add_argument('--block', action='store_true', help='Enable auto-blocking')
    parser.add_argument('--logfile', type=str, help='Custom log file path')
    parser.add_argument('--whitelist', type=str, nargs='+', help='Whitelisted IPs')
    parser.add_argument('--version', action='version', version=f'v{VERSION}')
    
    args = parser.parse_args()
    
    print_banner()
    
    detector = SSHDetector(
        threshold=args.threshold,
        window=args.window,
        whitelist=args.whitelist or [],
        auto_block=args.block
    )
    
    logfile = args.logfile
    if not logfile and not args.test:
        logfile = find_log_file()
        if not logfile:
            print("[!] No log file found. Use --test or specify --logfile")
            sys.exit(1)
    
    try:
        if args.test:
            test_log = args.logfile or "test_logs/sample_auth.log"
            detector.run_test(test_log)
        else:
            detector.run_monitor(logfile)
    except KeyboardInterrupt:
        print("\n\n[*] Stopped by user")
        detector.print_stats()

if __name__ == "__main__":
    main()