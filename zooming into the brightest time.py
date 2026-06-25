import h5py
import numpy as np
import matplotlib.pyplot as plt

f = h5py.File(
    r"C:\Users\aaroh\OneDrive\Desktop\FRBs\frb vs\FRB20180725A_waterfall.h5",
    "r"
)

data = f["frb"]["calibrated_wfall"][:]

burst = data[:, 61:101]

plt.figure(figsize=(10,6))

plt.imshow(
    burst,
    aspect="auto",
    origin="lower",
    vmin=np.nanpercentile(burst,5),
    vmax=np.nanpercentile(burst,99)
)

plt.colorbar(label="Signal Intensity")

plt.title("FRB Candidate Region")

plt.xlabel("Time Bin Around Peak")
plt.ylabel("Frequency Channel")

plt.show()