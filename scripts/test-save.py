import numpy as np

x = np.array([1,2,3])

np.save(
    r"Z:\HallmarkSearch\embeddings\test.npy",
    x
)

print("saved")