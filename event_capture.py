import sounddevice as sd
import numpy as np
import time

FS = 44100
THRESHOLD = 0.15

print("Listening...")

while True:
    audio = sd.rec(FS, samplerate=FS, channels=1, dtype='float32')
    sd.wait()

    audio = audio.flatten()
    audio = audio - np.mean(audio)

    peak = np.max(np.abs(audio))

    if peak > THRESHOLD:
        peak_index = np.argmax(np.abs(audio))

        timestamp = time.time()

        print(
            f"EVENT | "
            f"Time={timestamp:.6f} | "
            f"PeakIndex={peak_index} | "
            f"Peak={peak:.3f}"
        )

