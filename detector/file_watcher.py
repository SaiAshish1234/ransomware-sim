import time
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

SUSPICIOUS_EXTENSION = '.locked'
ALERT_THRESHOLD = 2  # alert after this many .locked files appear

class RansomwareFileHandler(FileSystemEventHandler):
    def __init__(self):
        self.locked_count = 0

    def on_created(self, event):
        if event.is_directory:
            return
        if event.src_path.endswith(SUSPICIOUS_EXTENSION):
            self.locked_count += 1
            msg = f"[FILE WATCHER] .locked file detected: {event.src_path} (total: {self.locked_count})"
            print(msg)
            logging.warning(msg)

            if self.locked_count >= ALERT_THRESHOLD:
                alert = f"[ALERT] RANSOMWARE BEHAVIOR DETECTED — {self.locked_count} files encrypted!"
                print(alert)
                logging.critical(alert)

    def on_deleted(self, event):
        # Original file deleted after encryption — another signal
        if not event.src_path.endswith(SUSPICIOUS_EXTENSION):
            msg = f"[FILE WATCHER] Original file deleted: {event.src_path}"
            print(msg)
            logging.info(msg)

def start_watcher(sandbox_path):
    handler = RansomwareFileHandler()
    observer = Observer()
    observer.schedule(handler, sandbox_path, recursive=True)
    observer.start()
    print(f"[FILE WATCHER] Monitoring {sandbox_path}")
    return observer