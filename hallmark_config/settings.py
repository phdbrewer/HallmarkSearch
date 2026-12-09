from pathlib import Path
from dotenv import load_dotenv

import os


ROOT = Path(
    __file__
).resolve().parent.parent

load_dotenv(
    ROOT / ".env"
)

DATA_DIR = ROOT / "data"

BOOK_DIR = DATA_DIR / "books"

CROP_DIR = DATA_DIR / "crops"

EMBEDDING_DIR = DATA_DIR / "embeddings"

LOG_DIR = DATA_DIR / "logs"

METADATA_DIR = DATA_DIR / "metadata"

POSTGRES_DB = os.getenv(
    "POSTGRES_DB"
)

POSTGRES_USER = os.getenv(
    "POSTGRES_USER"
)

POSTGRES_PASSWORD = os.getenv(
    "POSTGRES_PASSWORD"
)

QDRANT_HOST = os.getenv(
    "QDRANT_HOST",
    "localhost"
)

QDRANT_PORT = int(
    os.getenv(
        "QDRANT_PORT",
        6333
    )
)