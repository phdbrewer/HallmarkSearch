import psycopg
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(PROJECT_ROOT)
)

from hallmark_config.settings import *

def main():

    print(
        "Connecting to PostgreSQL..."
    )

    conn = psycopg.connect(

        host="localhost",

        port=5432,

        dbname=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD
    )

    cur = conn.cursor()

    cur.execute(
        "SELECT version();"
    )

    version = cur.fetchone()

    print(
        "\nConnected\n"
    )

    print(
        version[0]
    )

    cur.close()

    conn.close()

    print(
        "\nConnection closed."
    )


if __name__ == "__main__":

    main()