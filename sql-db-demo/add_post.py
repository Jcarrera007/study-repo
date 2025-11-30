import sqlite3
import sys
from pathlib import Path

DB_PATH = Path(__file__).parent / "demo.db"

USAGE = "Usage: python add_post.py <user_id> <title> <body> [category]"

def add_post(user_id: int, title: str, body: str, category: str = "general") -> int:
    conn = sqlite3.connect(DB_PATH)
    try:
        with conn:  # transaction
            cur = conn.execute(
                "INSERT INTO posts (user_id, title, body, category) VALUES (?, ?, ?, ?)",
                (user_id, title, body, category),
            )
        post_id = cur.lastrowid
    finally:
        conn.close()
    return post_id

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(USAGE)
        sys.exit(1)
    user_id = int(sys.argv[1])
    title = sys.argv[2]
    body = sys.argv[3]
    category = sys.argv[4] if len(sys.argv) > 4 else "general"
    pid = add_post(user_id, title, body, category)
    print(f"Inserted post id={pid} for user_id={user_id} category={category}")
