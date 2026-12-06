import os
import json
import time
from datetime import datetime

import numpy as np
import pymupdf
import torch
import pytesseract

from PIL import Image
from transformers import AutoProcessor
from transformers import AutoModel
## from paddleocr import PaddleOCR
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
import hashlib

from qdrant_client.models import (
    PointStruct
)
# ============================================================
# SETTINGS
# ============================================================

PDF_FILE = r"Z:\Research_Library\to_upload\booklet-waffensammlung.pdf"
##  PDF_FILE = r"Z:\HallmarkSearch\books\booklet-waffensammlung.pdf"
OUTPUT_DIR = r"Z:\HallmarkSearch\output"

EMBEDDING_DIR = r"Z:\HallmarkSearch\embeddings"

METADATA_DIR = r"Z:\HallmarkSearch\metadata"

LOG_DIR = r"Z:\HallmarkSearch\logs"

MODEL_NAME = "google/siglip-so400m-patch14-384"


# ============================================================
# CREATE DIRECTORIES
# ============================================================

for directory in [
    OUTPUT_DIR,
    EMBEDDING_DIR,
    METADATA_DIR,
    LOG_DIR
]:
    os.makedirs(directory, exist_ok=True)


# ============================================================
# LOG FILES
# ============================================================

PROGRESS_LOG = os.path.join(
    LOG_DIR,
    "progress.log"
)

ERROR_LOG = os.path.join(
    LOG_DIR,
    "errors.log"
)


# ============================================================
# START LOGGING
# ============================================================

run_start = datetime.now()

with open(
    PROGRESS_LOG,
    "a",
    encoding="utf-8"
) as log:

    log.write(
        f"\n\n{'='*60}\n"
        f"RUN STARTED: {run_start}\n"
        f"PDF: {PDF_FILE}\n"
        f"{'='*60}\n"
    )


# ============================================================
# LOAD MODEL
# ============================================================

device = (
    "cuda"
    if torch.cuda.is_available()
    else "cpu"
)

print(f"\nUsing device: {device}")

processor = AutoProcessor.from_pretrained(
    MODEL_NAME
)

model = AutoModel.from_pretrained(
    MODEL_NAME
)

model.to(device)

print("Model loaded")

qdrant = QdrantClient(
    host="localhost",
    port=6333
)

print("Qdrant connected")

##ocr = PaddleOCR(
##    use_angle_cls=True,
##    lang="en"
##)

print("OCR loaded")

# ============================================================
# OPEN PDF
# ============================================================

doc = pymupdf.open(PDF_FILE)

total_pages = len(doc)

print(
    f"\nTotal Pages: {total_pages}\n"
)

book_name = os.path.basename(
    PDF_FILE
)

success_count = 0
failed_count = 0

start_time = time.time()


# ============================================================
# PROCESS PAGES
# ============================================================

for page_num in range(total_pages):

    page_number = page_num + 1

    image_file = os.path.join(
        OUTPUT_DIR,
        f"page_{page_number:05d}.jpg"
    )

    embedding_file = os.path.join(
        EMBEDDING_DIR,
        f"page_{page_number:05d}.npy"
    )

    metadata_file = os.path.join(
        METADATA_DIR,
        f"page_{page_number:05d}.json"
    )

    # ========================================================
    # RESUME CAPABILITY
    # ========================================================

    if os.path.exists(embedding_file):

        print(
            f"Skipping page "
            f"{page_number}"
        )

        continue

    try:

        # ====================================================
        # PAGE PROGRESS
        # ====================================================

        elapsed = (
            time.time()
            - start_time
        )

        pages_done = page_number

        rate = (
            pages_done / elapsed
            if elapsed > 0
            else 0
        )

        remaining = (
            total_pages
            - pages_done
        )

        eta_seconds = (
            remaining / rate
            if rate > 0
            else 0
        )

        eta_minutes = (
            eta_seconds / 60
        )

        print(
            f"[{datetime.now():%H:%M:%S}] "
            f"Page "
            f"{page_number}/{total_pages} "
            f"({page_number/total_pages*100:.1f}%) "
            f"Rate={rate:.2f}/sec "
            f"ETA={eta_minutes:.1f} min"
        )

        # ====================================================
        # RENDER PAGE
        # ====================================================

        page = doc[page_num]

        pix = page.get_pixmap(
            matrix=pymupdf.Matrix(
                2,
                2
            )
        )

        pix.save(image_file)
        
##       ocr_result = ocr.ocr(
##            image_file
##        )

##        ocr_lines = []

##        for block in ocr_result:

##            if block is None:
##                continue

##            for line in block:

##                text = line[1][0]

##                ocr_lines.append(
##                    text
##                )

##        ocr_text = "\n".join(
##            ocr_lines
##        )
        ocr_text = ""

        image = (
            Image.open(
                image_file
            )
            .convert("RGB")
        )
         
     

        # ====================================================
        # CREATE EMBEDDING
        # ====================================================

        image = (
            Image.open(
                image_file
            )
            .convert("RGB")
        )

        inputs = processor(
            images=image,
            return_tensors="pt"
        )

        inputs = {
            k: v.to(device)
            for k, v in inputs.items()
        }

        with torch.no_grad():

            outputs = (
                model.vision_model(
                    **inputs
                )
            )

        embedding = (
            outputs.pooler_output
            .cpu()
            .numpy()
        )

        np.save(
            embedding_file,
            embedding
        )
        
        unique_id = int(

            hashlib.md5(
    
                f"{book_name}_{page_number}".encode()

            ).hexdigest()[:12],

            16

        )
        import hashlib

        qdrant.upsert(

            collection_name="hallmarks",

            points=[

                PointStruct(

                    id=unique_id,

                    vector=embedding[0].tolist(),

                    payload={

                        "book": book_name,

                        "page": page_number,

                        "image_file": image_file

                    }

                )

            ]

        )
       
        # ====================================================
        # SAVE METADATA
        # ====================================================


        metadata = {
            "book": book_name,
            "page": page_number,
            "ocr_text": ocr_text,
            "image_file": image_file,
            "embedding_file": embedding_file,
            "processed":
                str(datetime.now())
        }

        with open(
            metadata_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                metadata,
                f,
                indent=2
            )

        # ====================================================
        # LOG SUCCESS
        # ====================================================

        success_count += 1

        with open(
            PROGRESS_LOG,
            "a",
            encoding="utf-8"
        ) as log:

            log.write(
                f"{datetime.now()} | "
                f"SUCCESS | "
                f"{book_name} | "
                f"Page {page_number}\n"
            )

    except Exception as e:

        failed_count += 1

        print(
            f"ERROR ON PAGE "
            f"{page_number}"
        )

        print(str(e))

        with open(
            ERROR_LOG,
            "a",
            encoding="utf-8"
        ) as log:

            log.write(
                f"{datetime.now()} | "
                f"{book_name} | "
                f"Page {page_number} | "
                f"{str(e)}\n"
            )

        continue


# ============================================================
# SUMMARY
# ============================================================

elapsed = (
    time.time()
    - start_time
)

print("\n")
print("=" * 60)
print("INDEXING COMPLETE")
print("=" * 60)

print(
    f"Successful Pages : "
    f"{success_count}"
)

print(
    f"Failed Pages     : "
    f"{failed_count}"
)

print(
    f"Elapsed Minutes  : "
    f"{elapsed/60:.2f}"
)

print("=" * 60)

with open(
    PROGRESS_LOG,
    "a",
    encoding="utf-8"
) as log:

    log.write(
        f"\nRUN COMPLETE\n"
        f"Successful={success_count}\n"
        f"Failed={failed_count}\n"
        f"Minutes={elapsed/60:.2f}\n\n"
    )