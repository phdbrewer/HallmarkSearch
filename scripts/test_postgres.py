from pathlib import Path
from dotenv import load_dotenv

import os
import psycopg


ROOT = Path(
    r"Z:\HallmarkSearch"
)

load_dotenv(
    ROOT / ".env"
)


def main():

    print(
        "Connecting to PostgreSQL..."
    )

    conn = psycopg.connect(

        host="localhost",

        port=5432,

        dbname=os.getenv(
            "POSTGRES_DB"
        ),

        user=os.getenv(
            "POSTGRES_USER"
        ),

        password=os.getenv(
            "POSTGRES_PASSWORD"
        )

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