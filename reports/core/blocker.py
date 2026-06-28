# blocker.py - Automated firewall blocking using iptables
# Only executes if AUTO_BLOCK = True in config.py

import subprocess
import platform


def block_ip(ip):
    """
    Add iptables rule to drop all packets from attacking IP.
    Requires root/sudo privileges to execute.
    """
    if platform.system() != "Linux":
        print(f"[!] Firewall blocking only supported on Linux. Skipping block for {ip}")
        return

    try:
        # iptables command to DROP all incoming traffic from this IP
        cmd = ["sudo", "iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"]
        subprocess.run(cmd, check=True, capture_output=True)
        print(f"[+] BLOCKED: {ip} added to iptables DROP rules")
    except subprocess.CalledProcessError as e:
        print(f"[!] Failed to block {ip}: {e}")
    except Exception as e:
        print(f"[!] Unexpected error blocking {ip}: {e}")


def unblock_ip(ip):
    """Remove a previously blocked IP from iptables."""
    try:
        cmd = ["sudo", "iptables", "-D", "INPUT", "-s", ip, "-j", "DROP"]
        subprocess.run(cmd, check=True, capture_output=True)
        print(f"[+] UNBLOCKED: {ip} removed from iptables rules")
    except Exception as e:
        print(f"[!] Failed to unblock {ip}: {e}")


def list_blocked():
    """Show all currently blocked IPs."""
    try:
        result = subprocess.run(
            ["sudo", "iptables", "-L", "INPUT", "-n"],
            capture_output=True, text=True
        )
        print(result.stdout)
    except Exception as e:
        print(f"[!] Could not list iptables rules: {e}")