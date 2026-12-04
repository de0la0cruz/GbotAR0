#!/usr/bin/env python3
import time
from pathlib import Path
from datetime import datetime

lock = Path("/Users/edgardelacruz/Desktop/grokbot_publish_20261109/DRIVER.lock")
log = Path("/Users/edgardelacruz/Desktop/grokbot_publish_20261109/agng_vid_paced_run.log")
marker = "2026-11-16 19:27:52 ET LOCK_ACQUIRE"
deadline = time.time() + 540
print("WAIT_START", datetime.now().astimezone().isoformat())
while time.time() < deadline:
    t = log.read_text()
    if marker in t:
        after = t.split(marker, 1)[1]
        if "LOCK_RELEASE" in after and "SUMMARY" in after:
            print("COMPLETE", datetime.now().astimezone().isoformat())
            print(after[-5000:])
            break
    time.sleep(15)
else:
    print("STILL_RUNNING", datetime.now().astimezone().isoformat())
    print("lock_present", lock.exists())
    if lock.exists():
        print(lock.read_text())
    print(log.read_text()[-3500:])
