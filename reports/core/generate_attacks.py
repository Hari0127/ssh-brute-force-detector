# generate_attacks.py - Simulate SSH brute force attacks for testing
import time
import random
from datetime import datetime

def generate_attack():
    """Generate random SSH failure logs"""
    attackers = [
        "203.0.113.45", "198.51.100.23", "192.0.2.88",
        "185.220.101.12", "45.33.22.11", "104.248.0.5"
    ]
    users = ["root", "admin", "test", "ubuntu", "centos", "user", "guest"]
    
    log_file = "test_logs/sample_auth.log"
    
    while True:
        # Choose random attacker
        attacker = random.choice(attackers)
        user = random.choice(users)
        
        # Generate timestamp
        now = datetime.now().strftime("%b %d %H:%M:%S")
        
        # Random failure type
        failure = random.choice([
            f"Failed password for {user} from {attacker}",
            f"Failed password for invalid user {user} from {attacker}",
            f"Invalid user {user} from {attacker}"
        ])
        
        log_line = f"{now} server sshd[{random.randint(1000,9999)}]: {failure} port {random.randint(1024,65535)} ssh2\n"
        
        # Write to log
        with open(log_file, "a") as f:
            f.write(log_line)
        
        print(f"[+] Attack simulated: {attacker} - {user}")
        
        # Wait 1-3 seconds before next attack
        time.sleep(random.uniform(1, 3))

if __name__ == "__main__":
    print("🚀 Starting SSH attack simulator...")
    print("Press Ctrl+C to stop")
    try:
        generate_attack()
    except KeyboardInterrupt:
        print("\n🛑 Attack simulation stopped")