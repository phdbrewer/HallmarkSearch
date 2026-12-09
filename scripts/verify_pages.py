import psycopg
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(PROJECT_ROOT)
)

from hallmark_config.settings import *

conn = psycopg.connect(
    host="localhost",
    port=5432,
    dbname=POSTGRES_DB,
    user=POSTGRES_USER,
    password=POSTGRES_PASSWORD
)

cur = conn.cursor()

cur.execute("""

SELECT
    b.title,
    COUNT(*)
FROM pages p
JOIN books b
    ON p.book_id=b.id
GROUP BY b.title
ORDER BY b.title;

""")

for row in cur.fetchall():

    print(
        row[0],
        row[1]
    )

cur.close()
conn.close()