import sounddevice as sd
import numpy as np
import time

THRESHOLD = 0.2

def callback(indata, frames, time_info, status):
    volume = np.linalg.norm(indata)

    if volume > THRESHOLD:
        print("SOUND DETECTED")
        print("Timestamp:", time.time())

with sd.InputStream(device=None,
                    channels=1,
                    callback=callback):
    print("Listening...")
    while True:
        pass
