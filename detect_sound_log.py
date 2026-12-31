import subprocess
import wave
import numpy as np
import time

THRESHOLD = 2000
event_count = 0

log_file = open("events.txt", "a")

print("CHAT 150 Sound Detector Started...")
print("Logging events to events.txt")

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
    audio = np.frombuffer(
        wf.readframes(wf.getnframes()),
        dtype=np.int16
    )
    wf.close()

    level = np.max(np.abs(audio))

    if level > THRESHOLD:
        event_count += 1

        human_time = time.strftime("%H:%M:%S")
        epoch_time = time.time()

        log_line = (
            f"EVENT {event_count}, "
            f"TIME={human_time}, "
            f"TIMESTAMP={epoch_time}, "
            f"LEVEL={level}\n"
        )

        print(log_line.strip())

        log_file.write(log_line)
        log_file.flush()
