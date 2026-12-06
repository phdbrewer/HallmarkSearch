import numpy as np

from qdrant_client import QdrantClient

client = QdrantClient(
    host="localhost",
    port=6333
)

query = np.load(
    r"Z:\HallmarkSearch\embeddings\page_00001.npy"
)

results = client.query_points(
    collection_name="hallmarks",
    query=query[0].tolist(),
    limit=10
)

print(results)
