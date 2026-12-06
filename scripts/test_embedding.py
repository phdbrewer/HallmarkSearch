import torch
from PIL import Image
from transformers import AutoProcessor, AutoModel

MODEL = "google/siglip-so400m-patch14-384"

device = "cuda"

print("Loading model...")

processor = AutoProcessor.from_pretrained(MODEL)
model = AutoModel.from_pretrained(MODEL)

model.to(device)

print("GPU:", torch.cuda.get_device_name(0))

image = Image.open(
    r"Z:\HallmarkSearch\output\page1.jpg"
).convert("RGB")

inputs = processor(
    images=image,
    return_tensors="pt"
)

inputs = {
    k: v.to(device)
    for k, v in inputs.items()
}

with torch.no_grad():
    outputs = model.vision_model(**inputs)

embedding = outputs.pooler_output

print("Embedding Shape:")
print(embedding.shape)

print("Device:")
print(embedding.device)


import numpy as np

embedding = outputs.pooler_output

print("Saving embedding...")

np.save(
    r"Z:\HallmarkSearch\embeddings\page1_embedding.npy",
    embedding.cpu().numpy()
)

print("Embedding saved.")






