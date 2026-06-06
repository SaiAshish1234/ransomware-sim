import psutil
import time
import logging

CPU_THRESHOLD    = 40   # % CPU — mass encryption spikes CPU
IO_THRESHOLD     = 5_000_000  # bytes/sec write — ransomware writes heavily

def monitor_processes(duration=10):
    """
    Snapshot process activity looking for rapid file writes
    and high CPU — classic ransomware encryption signature.
    """
    print(f"[PROC MONITOR] Watching processes for {duration}s...")
    start = time.time()

    while time.time() - start < duration:
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
            try:
                cpu = proc.info['cpu_percent']
                io  = proc.io_counters().write_bytes if hasattr(proc, 'io_counters') else 0

                if cpu > CPU_THRESHOLD:
                    msg = f"[PROC MONITOR] High CPU — PID {proc.info['pid']} ({proc.info['name']}): {cpu:.1f}%"
                    print(msg)
                    logging.warning(msg)

                if io > IO_THRESHOLD:
                    msg = f"[PROC MONITOR] Heavy disk write — PID {proc.info['pid']} ({proc.info['name']}): {io/1e6:.1f} MB/s"
                    print(msg)
                    logging.warning(msg)

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        time.sleep(1)