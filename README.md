# Ransomware Behavior Simulator & Detector

> Educational cybersecurity project demonstrating ransomware attack patterns
> and real-time detection techniques. Built for research and portfolio purposes only.

---

## Overview

This project simulates ransomware behavior in a sandboxed environment and
detects it using blue team techniques. It covers the full attack-defense loop —
from initial file enumeration to live threat alerting and a browser dashboard.

---

## Quick Start

```bash
# 1. Clone the repo
git clone https://github.com/YOURUSERNAME/ransomware-sim.git
cd ransomware-sim

# 2. Install dependencies
pip install cryptography watchdog psutil flask

# 3. Create required folders and dummy target files
mkdir sandbox keys

# Windows
echo "Secret document" > sandbox\doc1.txt
echo "Report data"     > sandbox\report.txt
echo "User notes"      > sandbox\notes.txt

# Mac/Linux
echo "Secret document" > sandbox/doc1.txt
echo "Report data"     > sandbox/report.txt
echo "User notes"      > sandbox/notes.txt

# 4. Run the attack simulator
python main_sim.py

# 5. Run the detector (in a separate terminal)
python main_detector.py

# 6. Launch the dashboard
python main_dashboard.py
# Open http://127.0.0.1:5000 in your browser
```

> **Windows users:** Add the `ransomware_sim` folder to Windows Defender exclusions
> before running, or Defender will flag `encryptor.py` due to heuristic detection.
> (This is itself a sign the simulator behaves realistically.)

---

## Run Order

```
1. Start main_detector.py   ← blue team watching first
2. Run main_sim.py          ← red team attack
3. Open dashboard           ← see live alerts
```

---

## Project Structure

```
ransomware-sim/
├── main_sim.py              # Red team entry point
├── main_detector.py         # Blue team entry point
├── main_dashboard.py        # Flask dashboard server
├── sandbox/                 # Isolated target directory (safe)
├── simulator/               # Attack modules
│   ├── enumerator.py        # T1083 — file discovery
│   ├── encryptor.py         # T1486 — AES encryption
│   ├── note_dropper.py      # T1491 — ransom note
│   └── c2_beacon.py         # T1071 — C2 simulation
├── detector/                # Defense modules
│   ├── file_watcher.py      # Mass rename detection
│   ├── entropy_analyzer.py  # Shannon entropy scan
│   └── process_monitor.py   # CPU/IO anomaly detection
├── templates/
│   └── index.html           # Dashboard UI
└── detector.log             # Generated threat log (auto-created)
```

---

## How It Works

### Red Team (Simulator)
1. Scans `sandbox/` for target file extensions (.txt, .pdf, .jpg)
2. Generates an AES-128 key pair using Python `cryptography` (Fernet)
3. Encrypts each file and renames it with `.locked` extension
4. Drops a `README_RESTORE.txt` ransom note
5. Simulates a C2 beacon (localhost only — no real network traffic)

### Blue Team (Detector)
1. **File Watcher** — uses `watchdog` to monitor filesystem events in real time,
   alerting when `.locked` files appear above a threshold
2. **Entropy Analyzer** — calculates Shannon entropy on each file.
   Normal text scores ~3-5 bits/byte; encrypted files score ~7.5-8 bits/byte
3. **Process Monitor** — uses `psutil` to flag processes with abnormal
   CPU usage or disk write rates

### Dashboard
- Flask API exposes `/api/logs` and `/api/stats`
- Browser UI polls every 5 seconds for live updates
- Events color-coded: critical (red), warning (yellow), info (blue)

---

## MITRE ATT&CK Mapping

| Technique ID | Name | Implementation |
|---|---|---|
| T1083 | File and Directory Discovery | `enumerator.py` scans for target extensions |
| T1486 | Data Encrypted for Impact | `encryptor.py` applies AES-128 via Fernet |
| T1491 | Defacement / Note Drop | `note_dropper.py` writes README_RESTORE.txt |
| T1071 | Application Layer Protocol | `c2_beacon.py` simulates HTTP C2 callback |
| T1057 | Process Discovery | `process_monitor.py` watches CPU/IO anomalies |

---

## Key Concepts Learned

- **Shannon Entropy** — mathematical measure of randomness used to detect encryption
- **C2 Communication** — how malware phones home and exfiltrates keys
- **Filesystem Monitoring** — real-time event-driven detection using watchdog
- **False Positives** — process monitoring flagged legitimate apps (Spotify, Chrome),
  illustrating the baseline problem real SOC teams face
- **MITRE ATT&CK Framework** — industry standard for mapping attacker behavior

---

## Tools & Libraries

| Library | Purpose |
|---|---|
| `cryptography` | AES-128 encryption via Fernet |
| `watchdog` | Real-time filesystem monitoring |
| `psutil` | Process and system metrics |
| `flask` | REST API + dashboard server |

---

## Safety Notes

- All file operations are strictly sandboxed to the `sandbox/` directory
- The C2 beacon sends no real network traffic — payload is printed to console only
- Built and tested on Windows 11 with Python 3.14
- `keys/` and `*.locked` files are excluded from the repo via `.gitignore`

---

## Disclaimer

This project is intended solely for educational purposes and security research.
Do not use outside of the provided sandbox environment.
The author is not responsible for any misuse of this code.

---

*Built for educational purposes. Do not run outside the sandbox directory.*
