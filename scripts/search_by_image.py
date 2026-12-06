import sys

import torch

from PIL import Image

from transformers import (
    AutoProcessor,
    AutoModel
)

from qdrant_client import (
    QdrantClient
)

MODEL_NAME = "google/siglip-so400m-patch14-384"

TOP_K = 10


# =====================================================
# GET IMAGE PATH
# =====================================================

if len(sys.argv) < 2:

    print(
        "Usage:\n"
        "python search_by_image.py image.jpg"
    )

    sys.exit()

IMAGE_FILE = sys.argv[1]


# =====================================================
# GPU
# =====================================================

device = (
    "cuda"
    if torch.cuda.is_available()
    else "cpu"
)

print(f"Using device: {device}")


# =====================================================
# LOAD MODEL
# =====================================================

print("Loading model...")

processor = AutoProcessor.from_pretrained(
    MODEL_NAME
)

model = AutoModel.from_pretrained(
    MODEL_NAME
)

model.to(device)

print("Model loaded")


# =====================================================
# LOAD IMAGE
# =====================================================

image = Image.open(
    IMAGE_FILE
).convert("RGB")

inputs = processor(
    images=image,
    return_tensors="pt"
)

inputs = {
    k: v.to(device)
    for k, v in inputs.items()
}


# =====================================================
# CREATE EMBEDDING
# =====================================================

print("Generating embedding...")

with torch.no_grad():

    outputs = model.vision_model(
        **inputs
    )

embedding = (
    outputs.pooler_output
    .cpu()
    .numpy()[0]
)

print("Embedding complete")


# =====================================================
# CONNECT TO QDRANT
# =====================================================

client = QdrantClient(
    host="localhost",
    port=6333
)

print("Connected to Qdrant")


# =====================================================
# SEARCH
# =====================================================

results = client.query_points(
    collection_name="hallmarks",
    query=embedding.tolist(),
    limit=TOP_K
)

print()
print("=" * 60)
print("TOP MATCHES")
print("=" * 60)
print()


for rank, point in enumerate(
    results.points,
    start=1
):

    payload = point.payload

    print(
        f"#{rank}"
    )

    print(
        f"Score : "
        f"{point.score:.6f}"
    )

    print(
        f"Book  : "
        f"{payload.get('book')}"
    )

    print(
        f"Page  : "
        f"{payload.get('page')}"
    )

    print(
        f"Image : "
        f"{payload.get('image_file')}"
    )

    print("-" * 60)