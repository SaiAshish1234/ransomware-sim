import os
import sys
import time
import logging
import threading

sys.path.insert(0, os.path.dirname(__file__))

from detector.file_watcher     import start_watcher
from detector.entropy_analyzer import scan_for_encrypted_files
from detector.process_monitor  import monitor_processes

SANDBOX_PATH = os.path.join(os.path.dirname(__file__), 'sandbox')
LOG_FILE     = os.path.join(os.path.dirname(__file__), 'detector.log')

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.DEBUG,
    format='%(asctime)s %(levelname)s %(message)s'
)

def main():
    print("=" * 50)
    print("  RANSOMWARE DETECTOR — Phase 2 (Blue Team)")
    print("=" * 50)

    # 1. Entropy scan — check current state of sandbox
    print("\n--- Entropy scan ---")
    scan_for_encrypted_files(SANDBOX_PATH)

    # 2. Start live file watcher in background
    print("\n--- Starting live file watcher ---")
    observer = start_watcher(SANDBOX_PATH)

    # 3. Run process monitor in a thread
    print("\n--- Starting process monitor (10s) ---")
    proc_thread = threading.Thread(target=monitor_processes, args=(10,))
    proc_thread.start()
    proc_thread.join()

    # 4. Keep watcher alive for 30 more seconds
    print("\n[DETECTOR] Watching for 30s — run main_sim.py in another terminal now!")
    try:
        time.sleep(30)
    except KeyboardInterrupt:
        pass
    finally:
        observer.stop()
        observer.join()
        print(f"\n[DONE] Alerts saved to {LOG_FILE}")

if __name__ == '__main__':
    main()