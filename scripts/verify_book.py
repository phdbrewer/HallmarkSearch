from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(PROJECT_ROOT)
)

from hallmark_config.settings import *
import psycopg


def get_connection():

    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD
    )


def main():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        SELECT
            id,
            title,
            total_pages
        FROM books
        ORDER BY title;
    """)

    books = cur.fetchall()

    print()
    print("=" * 60)
    print("BOOKS")
    print("=" * 60)

    for book in books:

        print()
        print(book[0])
        print(book[1])
        print(f"Pages: {book[2]}")

    cur.close()
    conn.close()


if __name__ == "__main__":
    main()