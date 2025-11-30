import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "demo.db"
SCHEMA_PATH = Path(__file__).parent / "schema.sql"
SEED_PATH = Path(__file__).parent / "seed.sql"


def run_sql_file(conn: sqlite3.Connection, sql_path: Path):
    with sql_path.open("r", encoding="utf-8") as f:
        sql = f.read()
    # executescript can run multiple statements separated by ;
    conn.executescript(sql)


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA journal_mode = WAL;")
    conn.execute("PRAGMA synchronous = NORMAL;")

    run_sql_file(conn, SCHEMA_PATH)
    run_sql_file(conn, SEED_PATH)

    # Quick verification
    cur = conn.execute(
        """
        SELECT u.name, p.title
        FROM posts p
        JOIN users u ON u.id = p.user_id
        ORDER BY p.created_at DESC
        LIMIT 5;
        """
    )
    rows = cur.fetchall()
    for name, title in rows:
        print(f"{name}: {title}")

    conn.close()
    print(f"Database initialized at: {DB_PATH}")


if __name__ == "__main__":
    main()
