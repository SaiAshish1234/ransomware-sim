import urllib.request
import json
from datetime import datetime

def send_beacon(victim_id, key_id):
    """
    Real ransomware sends the key to attacker's server here.
    We beacon to localhost — nothing actually leaves your machine.
    """
    payload = {
        "victim_id": victim_id,
        "key_id": key_id,
        "timestamp": datetime.now().isoformat(),
        "files_encrypted": True
    }
    print(f"[C2] Simulated beacon payload: {json.dumps(payload, indent=2)}")
    print("[C2] (In real ransomware, this would send the key to attacker's server)")