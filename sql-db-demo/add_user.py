import sqlite3
import sys
from pathlib import Path

DB_PATH = Path(__file__).parent / "demo.db"

USAGE = "Usage: python add_user.py <email> <name>"

def add_user(email: str, name: str) -> int:
    conn = sqlite3.connect(DB_PATH)
    try:
        with conn:  # implicit transaction
            cur = conn.execute(
                "INSERT INTO users (email, name) VALUES (?, ?)", (email, name)
            )
        user_id = cur.lastrowid
    except sqlite3.IntegrityError as e:
        print(f"Error: {e}. (Email probably already exists.)")
        user_id = -1
    finally:
        conn.close()
    return user_id

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(USAGE)
        sys.exit(1)
    email, name = sys.argv[1:3]
    new_id = add_user(email, name)
    if new_id > 0:
        print(f"Inserted user id={new_id} email={email} name={name}")
    else:
        sys.exit(1)
