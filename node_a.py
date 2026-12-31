import sounddevice as sd
import numpy as np
import socket
import time

HOST = "IP_OF_NODE_B"
PORT = 5000

fs = 44100

while True:
    audio = sd.rec(fs, samplerate=fs, channels=1, dtype='float32')
    sd.wait()

    rms = np.sqrt(np.mean(audio**2))

    if rms > 0.1:
        timestamp = time.time()

        s = socket.socket()
        s.connect((HOST, PORT))
        s.send(str(timestamp).encode())
        s.close()

        print("Event:", timestamp)
