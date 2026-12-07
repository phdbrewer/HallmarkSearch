from pathlib import Path
from dotenv import load_dotenv

import os
import sys

import psycopg
from qdrant_client import QdrantClient


ROOT = Path(
    r"Z:\HallmarkSearch"
)

load_dotenv(
    ROOT / ".env"
)


def check_directory(
    directory
):

    if directory.exists():

        print(
            f"[PASS] {directory}"
        )

        return True

    print(
        f"[FAIL] {directory}"
    )

    return False


def check_postgres():

    try:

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

        version = cur.fetchone()[0]

        print(
            "[PASS] PostgreSQL"
        )

        print(
            f"       {version}"
        )

        conn.close()

        return True

    except Exception as e:

        print(
            "[FAIL] PostgreSQL"
        )

        print(
            e
        )

        return False


def check_qdrant():

    try:

        client = QdrantClient(

            host=os.getenv(
                "QDRANT_HOST",
                "localhost"
            ),

            port=int(
                os.getenv(
                    "QDRANT_PORT",
                    6333
                )
            )

        )

        collections = (
            client.get_collections()
        )

        print(
            "[PASS] Qdrant"
        )

        print(
            f"       Collections: "
            f"{len(collections.collections)}"
        )

        return True

    except Exception as e:

        print(
            "[FAIL] Qdrant"
        )

        print(
            e
        )

        return False


def main():

    print()
    print("=" * 60)
    print("HALLMARKSEARCH SYSTEM CHECK")
    print("=" * 60)
    print()

    checks = []

    directories = [

    ROOT / "config",

    ROOT / "data",

    ROOT / "data" / "books",

    ROOT / "data" / "crops",

    ROOT / "data" / "embeddings",

    ROOT / "data" / "logs",

    ROOT / "data" / "metadata",

    ROOT / "docker",

    ROOT / "scripts",

    ROOT / "sql"

]

    print("Directories")
    print("-" * 30)

    for directory in directories:

        checks.append(
            check_directory(
                directory
            )
        )

    print()
    print("Services")
    print("-" * 30)

    checks.append(
        check_postgres()
    )

    checks.append(
        check_qdrant()
    )

    print()
    print("=" * 60)

    if all(checks):

        print(
            "SYSTEM STATUS: PASS"
        )

        sys.exit(0)

    print(
        "SYSTEM STATUS: FAIL"
    )

    sys.exit(1)


if __name__ == "__main__":

    main()