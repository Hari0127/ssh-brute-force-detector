# logger.py - Logs attacks and generates incident reports
# Every SOC tool needs proper audit trail documentation

import os
import json
from datetime import datetime
from config import REPORT_DIR

# Ensure reports directory exists
os.makedirs(REPORT_DIR, exist_ok=True)

INCIDENT_LOG = "reports/incidents.log"


def log_attack(ip, count, timestamp):
    """
    Append attack details to the running incident log.
    Creates audit trail for compliance and investigation.
    """
    entry = f"[{timestamp}] BRUTE_FORCE_DETECTED | IP: {ip} | Attempts: {count}\n"
    with open(INCIDENT_LOG, "a") as f:
        f.write(entry)
    print(f"[*] Incident logged to {INCIDENT_LOG}")


def generate_report(ip, count, timestamp):
    """
    Generate a structured JSON incident report.
    JSON format makes it easy to ingest into SIEM tools like Splunk.
    """
    report = {
        "incident_type": "SSH_BRUTE_FORCE",
        "severity": "HIGH",
        "source_ip": ip,
        "failed_attempts": count,
        "detected_at": timestamp,
        "recommended_action": "Block IP at firewall, investigate source",
        "mitre_technique": "T1110 - Brute Force",
        "status": "OPEN"
    }

    # Save as individual JSON file per incident
    filename = f"{REPORT_DIR}incident_{ip.replace('.','_')}_{timestamp.replace(' ','_').replace(':','-')}.json"
    with open(filename, "w") as f:
        json.dump(report, f, indent=2)

    print(f"[*] Incident report saved: {filename}")
    return report