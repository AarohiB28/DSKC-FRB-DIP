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

print("Waterfall shape:", data.shape)
print("Frequency shape:", freq.shape)
print("Time shape:", time.shape)

print("\nFirst 10 frequency values:")
print(freq[:10])

print("\nFirst 10 time values:")
print(time[:10])


# Enhanced Waterfall Plot

plt.figure(figsize=(12,6))

plt.imshow(
    data,
    aspect="auto",
    origin="lower",
    vmin=np.nanpercentile(data,5),
    vmax=np.nanpercentile(data,99)
)

plt.colorbar(label="Signal Intensity")

plt.title("FRB20180725A - Calibrated Waterfall")

plt.xlabel("Time Bin")
plt.ylabel("Frequency Channel")

plt.tight_layout()

plt.show()

#find the brightest location
row, col = np.unravel_index(
    np.nanargmax(data),
    data.shape
)

print("Brightest pixel row =", row)
print("Brightest pixel column =", col)

print("Frequency =", freq[row], "MHz")