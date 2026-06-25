import h5py
import numpy as np
import matplotlib.pyplot as plt

# Load FRB Data

f = h5py.File(
    r"C:\Users\aaroh\OneDrive\Desktop\FRBs\frb vs\FRB20180725A_waterfall.h5",
    "r"
)

data = f["frb"]["calibrated_wfall"][:]

# Basic Statistics

print("\n===== FRB DATA STATISTICS =====")

print("Shape =", data.shape)
print("Mean =", np.nanmean(data))
print("Standard Deviation =", np.nanstd(data))
print("Minimum =", np.nanmin(data))
print("Maximum =", np.nanmax(data))

# Brightest pixel location

row, col = np.unravel_index(
    np.nanargmax(data),
    data.shape
)

print("\nBrightest Pixel Location")
print("Frequency Channel =", row)
print("Time Bin =", col)

# WATERFALL IMAGE


plt.figure(figsize=(12,6))

plt.imshow(
    data,
    aspect="auto",
    origin="lower",
    vmin=np.nanpercentile(data, 5),
    vmax=np.nanpercentile(data, 99)
)

cbar = plt.colorbar()
cbar.set_label("Signal Intensity")

plt.title(
    "FRB20180725A Calibrated Waterfall Plot",
    fontsize=14
)

plt.xlabel(
    "Time Bin",
    fontsize=12
)

plt.ylabel(
    "Frequency Channel",
    fontsize=12
)

plt.tight_layout()

plt.show()


# HISTOGRAM


clean_data = data[np.isfinite(data)]

plt.figure(figsize=(10,6))

plt.hist(
    clean_data,
    bins=100
)

plt.title(
    "Histogram of FRB Signal Intensities",
    fontsize=14
)

plt.xlabel(
    "Signal Intensity",
    fontsize=12
)

plt.ylabel(
    "Number of Pixels",
    fontsize=12
)

plt.grid(alpha=0.3)

plt.tight_layout()

plt.show()