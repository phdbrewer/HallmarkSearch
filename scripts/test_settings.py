from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(PROJECT_ROOT)
)

from hallmark_config.settings import *

print("ROOT:")
print(ROOT)

print()
print("BOOK_DIR:")
print(BOOK_DIR)

print()
print("POSTGRES_DB:")
print(POSTGRES_DB)