import numpy as np
from scipy.io import wavfile
from scipy.signal import correlate

fs1, x1 = wavfile.read("sync_pi2.wav")
fs2, x2 = wavfile.read("sync_pi1.wav")

x1 = x1.astype(np.float64)
x2 = x2.astype(np.float64)

x1 = x1 - np.mean(x1)
x2 = x2 - np.mean(x2)

corr = correlate(x1, x2, mode="full")

lag = np.argmax(corr) - (len(x2) - 1)

tdoa = lag / fs1

print("Sampling Rate :", fs1)
print("Sample Delay  :", lag)
print("TDOA Seconds  :", tdoa)
print("TDOA ms       :", tdoa * 1000)

