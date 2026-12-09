
from qdrant_client import QdrantClient
from pathlib import Path
import sys
import psycopg
PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(PROJECT_ROOT)
)

from hallmark_config.settings import *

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
            dbname=POSTGRES_DB,
            user=POSTGRES_USER,
            password=POSTGRES_PASSWORD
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

def check_module(name):

    try:

        __import__(name)

        print(
            f"[PASS] Python Module: {name}"
        )

        return True

    except Exception as e:

        print(
            f"[FAIL] Python Module: {name}"
        )

        print(e)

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

    PROJECT_ROOT / "config",

    PROJECT_ROOT / "data",

    PROJECT_ROOT / "data" / "books",

    PROJECT_ROOT / "data" / "crops",

    PROJECT_ROOT / "data" / "embeddings",

    PROJECT_ROOT / "data" / "logs",

    PROJECT_ROOT / "data" / "metadata",

    PROJECT_ROOT / "docker",

    PROJECT_ROOT / "scripts",

    PROJECT_ROOT / "sql"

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
    check_module("psycopg")
    check_module("dotenv")
    check_module("qdrant_client")
    check_module("pymupdf")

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