import psycopg
import pymupdf
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(PROJECT_ROOT)
)

from hallmark_config.settings import *

def get_connection():

    return psycopg.connect(

        host="localhost",

        port=5432,

        dbname=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD
    )


def create_book_record(
    conn,
    pdf_path
):

    doc = pymupdf.open(
        pdf_path
    )

    total_pages = len(doc)

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO books
        (
            title,
            source_file,
            total_pages
        )
        VALUES
        (
            %s,
            %s,
            %s
        )
        RETURNING id
        ;
        """,
        (
            pdf_path.stem,
            str(pdf_path),
            total_pages
        )
    )

    book_id = cur.fetchone()[0]

    conn.commit()

    cur.close()

    doc.close()

    return (
        book_id,
        total_pages
    )


def create_page_records(
    conn,
    book_id,
    total_pages
):

    cur = conn.cursor()

    for page_number in range(
        1,
        total_pages + 1
    ):

        cur.execute(
            """
            INSERT INTO pages
            (
                book_id,
                page_number
            )
            VALUES
            (
                %s,
                %s
            );
            """,
            (
                book_id,
                page_number
            )
        )

    conn.commit()

    cur.close()


def main():

    if len(sys.argv) < 2:

        print(
            "\nUsage:\n"
            "python load_book.py "
            "book.pdf\n"
        )

        return

    pdf_path = Path(
        sys.argv[1]
    )

    if not pdf_path.exists():

        print(
            f"\nNot found:\n"
            f"{pdf_path}\n"
        )

        return

    print(
        "\nConnecting..."
    )

    conn = get_connection()

    print(
        "Connected."
    )

    print(
        f"\nLoading:\n"
        f"{pdf_path.name}"
    )

    book_id, total_pages = (
        create_book_record(
            conn,
            pdf_path
        )
    )

    print(
        f"\nBook ID:\n"
        f"{book_id}"
    )

    print(
        f"\nPages:\n"
        f"{total_pages}"
    )

    create_page_records(
        conn,
        book_id,
        total_pages
    )

    print(
        "\nPages inserted."
    )

    conn.close()

    print(
        "\nDone."
    )


if __name__ == "__main__":

    main()