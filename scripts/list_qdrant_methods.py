from qdrant_client import QdrantClient

client = QdrantClient(
    host="localhost",
    port=6333
)

print(type(client))

methods = [m for m in dir(client) if not m.startswith("_")]

for m in sorted(methods):
    print(m)