import os
import hashlib
from datetime import datetime


LOG_DIR = "logs/system_logs"



def ensure_dir():
    if not os.path.exists(LOG_DIR):
        os.makedirs(LOG_DIR)



def generate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()



def save_snapshot(process_data, username, role):
    ensure_dir()

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    log_file = f"{LOG_DIR}/snapshot_{timestamp}.log"
    hash_file = log_file + ".hash"

    with open(log_file, "w") as f:
        f.write("=== SECURE SYSTEM OBSERVER SNAPSHOT ===\n")
        f.write(f"User: {username}\n")
        f.write(f"Role: {role}\n")
        f.write(f"Timestamp: {timestamp}\n\n")
        f.write(process_data)

    file_hash = generate_hash(log_file)

    with open(hash_file, "w") as f:
        f.write(file_hash)

    print("\n[+] Snapshot saved")
    print("[+] Integrity hash created")



def security_alert(message, username):
    ensure_dir()

    alert_file = f"{LOG_DIR}/security_alerts.log"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(alert_file, "a") as f:
        f.write(f"[{timestamp}] USER: {username} - {message}\n")