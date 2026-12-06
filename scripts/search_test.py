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

print()

for point in results.points:

    print(
        f"Score: {point.score:.6f}"
    )

    print(
        f"Book: {point.payload['book']}"
    )

    print(
        f"Page: {point.payload['page']}"
    )

    print(
        f"Image: {point.payload['image_file']}"
    )

    print()
