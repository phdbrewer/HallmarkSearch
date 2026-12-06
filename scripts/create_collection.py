from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance

client = QdrantClient(
    host="localhost",
    port=6333
)

client.create_collection(
    collection_name="hallmarks",
    vectors_config=VectorParams(
        size=1152,
        distance=Distance.COSINE
    )
)

print("Collection created")
