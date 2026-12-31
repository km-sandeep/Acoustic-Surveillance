import soundfile as sf
import numpy as np

x, fs = sf.read("test.wav")

print("Shape:", x.shape)

L = x[:,0]
R = x[:,1]

corr = np.corrcoef(L, R)[0,1]

print("Correlation =", corr)
print("Mean Difference =", np.mean(np.abs(L-R)))
