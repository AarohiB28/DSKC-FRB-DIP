#Build a Time Profile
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


#find the brightest time 
ts = np.nanmean(data, axis=0)

plt.figure(figsize=(10,4))

plt.plot(ts)

plt.title("Average Signal vs Time")

plt.xlabel("Time Bin")

plt.ylabel("Average Intensity")

plt.grid(True)

plt.show()

peak_time = np.nanargmax(ts)

print("Peak Time Bin =", peak_time)

print("Peak Value =", ts[peak_time])

peak_time = np.nanargmax(ts)

time_start = max(0, peak_time - 20)
time_end = min(data.shape[1], peak_time + 20)

burst = data[:, time_start:time_end]

print("Burst shape =", burst.shape)