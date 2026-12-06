from pathlib import Path

ROOT = Path(
    r"Z:\HallmarkSearch"
)

BOOK_DIR = ROOT / "books"
OUTPUT_DIR = ROOT / "output"
EMBEDDING_DIR = ROOT / "embeddings"
CROP_DIR = ROOT / "crops"
METADATA_DIR = ROOT / "metadata"
LOG_DIR = ROOT / "logs"

QDRANT_HOST = "localhost"
QDRANT_PORT = 6333

POSTGRES_HOST = "localhost"
POSTGRES_PORT = 5432