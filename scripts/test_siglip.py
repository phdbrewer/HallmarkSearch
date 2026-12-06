import torch

from transformers import AutoProcessor
from transformers import AutoModel

MODEL = "google/siglip-so400m-patch14-384"

print("Loading processor...")
processor = AutoProcessor.from_pretrained(MODEL)

print("Loading model...")
model = AutoModel.from_pretrained(MODEL)

print("Success!")