# config.py - Universal configuration for Windows & Linux
import platform
import os

# Detect operating system
OS_TYPE = platform.system()
IS_WINDOWS = OS_TYPE == "Windows"
IS_LINUX = OS_TYPE == "Linux"

# Log file paths based on OS
if IS_WINDOWS:
    # Windows: Use Event Log or OpenSSH logs
    LOG_FILE = "C:/ProgramData/ssh/logs/sshd.log"  # If OpenSSH installed
    # Alternative: Use Windows Event Log
    USE_EVENT_LOG = True
    EVENT_LOG_NAME = "Security"
    EVENT_ID_FAILED = 4625
else:
    # Linux paths
    if os.path.exists("/var/log/auth.log"):
        LOG_FILE = "/var/log/auth.log"
    elif os.path.exists("/var/log/secure"):
        LOG_FILE = "/var/log/secure"
    else:
        LOG_FILE = "/var/log/auth.log"  # Default
    USE_EVENT_LOG = False

# Detection settings
THRESHOLD = 5
TIME_WINDOW = 300  # 5 minutes
WHITELIST = ["127.0.0.1", "::1"]

# Report directory
REPORT_DIR = "reports/"

# Auto-block based on OS
AUTO_BLOCK = False  # Set to True only after testing
if IS_WINDOWS:
    BLOCK_METHOD = "windows_firewall"
else:
    BLOCK_METHOD = "iptables"