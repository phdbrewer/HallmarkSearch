import numpy as np

x = np.load(
    r"Z:\HallmarkSearch\embeddings\page_00001.npy"
)

print(x.shape)
print(x.min())
print(x.max())