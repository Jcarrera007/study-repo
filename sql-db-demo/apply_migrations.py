import sqlite3
from pathlib import Path

MIGRATIONS_DIR = Path(__file__).parent / "migrations"
DB_PATH = Path(__file__).parent / "demo.db"


def get_applied_migrations(conn: sqlite3.Connection) -> set:
    conn.execute("CREATE TABLE IF NOT EXISTS _migrations (name TEXT PRIMARY KEY, applied_at DATETIME DEFAULT CURRENT_TIMESTAMP)")
    rows = conn.execute("SELECT name FROM _migrations").fetchall()
    return {r[0] for r in rows}


def apply_migration(conn: sqlite3.Connection, migration_path: Path):
    name = migration_path.name
    with migration_path.open("r", encoding="utf-8") as f:
        sql = f.read()
    with conn:  # transaction
        conn.executescript(sql)
        conn.execute("INSERT INTO _migrations (name) VALUES (?)", (name,))


def main():
    conn = sqlite3.connect(DB_PATH)
    applied = get_applied_migrations(conn)
    migrations = sorted(p for p in MIGRATIONS_DIR.glob("*.sql"))
    to_apply = [m for m in migrations if m.name not in applied]

    if not to_apply:
        print("No new migrations to apply.")
    for m in to_apply:
        print(f"Applying migration: {m.name}")
        apply_migration(conn, m)
    conn.close()
    print("Done.")

if __name__ == "__main__":
    main()
