import subprocess
import wave
import numpy as np
import time

THRESHOLD = 2000

while True:
    subprocess.run([
        "arecord",
        "-D", "plughw:2,0",
        "-d", "1",
        "-f", "S16_LE",
        "-r", "44100",
        "temp.wav"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    wf = wave.open("temp.wav", "rb")
    audio = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)

    level = np.max(np.abs(audio))

    if level > THRESHOLD:
        print("SOUND DETECTED")
        print("Timestamp:", time.time())
        print("Level:", level)
