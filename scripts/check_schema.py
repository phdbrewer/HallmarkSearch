from pathlib import Path
import sys
import psycopg
PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(PROJECT_ROOT)
)

from hallmark_config.settings import *

EXPECTED_TABLES = {
    "books",
    "pages",
    "entries",
    "entry_aliases",
    "marks"
}


def get_connection():

    return psycopg.connect(
        host="localhost",
        port=5432,
        dbname=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD
    )


def main():

    print()
    print("=" * 60)
    print("SCHEMA CHECK")
    print("=" * 60)
    print()

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema='public'
        ;
        """
    )

    tables = {

        row[0]
        for row in cur.fetchall()

    }

    missing = (
        EXPECTED_TABLES - tables
    )

    if not missing:

        print(
            "[PASS] All expected tables found"
        )

    else:

        print(
            "[FAIL] Missing tables"
        )

        for table in sorted(missing):

            print(
                f"  {table}"
            )

    print()

    print(
        "Tables Found:"
    )

    print()

    for table in sorted(tables):

        print(
            f"  {table}"
        )

    cur.close()

    conn.close()


if __name__ == "__main__":

    main()