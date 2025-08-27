import os
import threading
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

LOG_FILE = "forensics_log.txt"
LOG_FILE_ABS = os.path.abspath(LOG_FILE)


class ForensicsHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory and not self._is_log_file(event.src_path):
            self._log_event("CREATED", event.src_path)

    def on_deleted(self, event):
        if not event.is_directory and not self._is_log_file(event.src_path):
            self._log_event("DELETED", event.src_path)

    def on_modified(self, event):
        if not event.is_directory and not self._is_log_file(event.src_path):
            self._log_event("MODIFIED", event.src_path)

    def _log_event(self, action, path):
        line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} - [{action}] {path}\n"
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line)

    def _is_log_file(self, path):
        return os.path.abspath(path) == LOG_FILE_ABS


def start_background_monitor(paths=None):
    """
    Start watchdog observer(s) in a background thread.
    Monitors multiple folders if given.
    Defaults: User Documents and Downloads.
    """
    if paths is None:
        home = os.path.expanduser("~")
        paths = []
        for folder in ["Documents", "Downloads"]:
            candidate = os.path.join(home, folder)
            if os.path.exists(candidate):
                paths.append(candidate)
        if not paths:
            paths = [os.getcwd()]  # fallback to current directory

    def _run():
        observers = []
        handler = ForensicsHandler()
        for p in paths:
            obs = Observer()
            obs.schedule(handler, p, recursive=True)
            obs.start()
            observers.append(obs)
            print(f"[Forensics] Monitoring started on: {p}")

        try:
            while True:
                time.sleep(1)
        finally:
            for obs in observers:
                obs.stop()
                obs.join()

    threading.Thread(target=_run, daemon=True).start()
