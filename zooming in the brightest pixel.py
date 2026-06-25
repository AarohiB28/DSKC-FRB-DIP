import h5py
import numpy as np
import matplotlib.pyplot as plt

# ==========================
# Load FRB File
# ==========================

f = h5py.File(
    r"C:\Users\aaroh\OneDrive\Desktop\FRBs\frb vs\FRB20180725A_waterfall.h5",
    "r"
)

data = f["frb"]["calibrated_wfall"][:]

# Check Axes Information

freq = f["frb"]["plot_freq"][:]
time = f["frb"]["plot_time"][:]

row = 1301
# zoomed Waterfall Plot

zoom = data[
    max(0, row-500):row+500,
    :
]

plt.figure(figsize=(10,6))

plt.imshow(
    zoom,
    aspect="auto",
    origin="lower",
    vmin=np.nanpercentile(zoom,5),
    vmax=np.nanpercentile(zoom,99)
)

plt.colorbar(label="Signal Intensity")

plt.title(
    "Zoomed Waterfall Around Brightest Frequency"
)

plt.xlabel("Time Bin")
plt.ylabel("Frequency Channels (Zoomed)")

plt.show()

print("Zoom shape:", zoom.shape)
