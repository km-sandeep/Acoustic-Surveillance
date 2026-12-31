import time
import subprocess
from datetime import datetime

TARGET_HOUR = 15
TARGET_MIN = 47
TARGET_SEC = 0

print("Waiting for synchronized start time...")

while True:
    now = datetime.now()

    if (now.hour == TARGET_HOUR and
        now.minute == TARGET_MIN and
        now.second >= TARGET_SEC):
        break

    time.sleep(0.1)

print("Recording started!")

subprocess.run([
    "arecord",
    "-D", "plughw:2,0",
    "-f", "S16_LE",
    "-r", "48000",
    "-c", "1",
    "-d", "10",
    "sync.wav"
])

print("Recording complete!")
