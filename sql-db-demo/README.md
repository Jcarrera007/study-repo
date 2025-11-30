# SQL Database Demo (SQLite)

This minimal example shows how to create and use an SQL database using SQLite (serverless, file-based DB).

## Files
- `schema.sql`: Tables and indexes.
- `seed.sql`: Sample data inserts.
- `init_db.py`: Initializes `demo.db`, applies schema and seeds, prints a quick join.

## Quick Start

### Initialize the database
```bash
python3 sql-db-demo/init_db.py
```
You should see a few `name: title` lines and the path to `demo.db`.

### Add a new user (Python helper)
Use the helper script (safer parameterized insert):
```bash
python3 sql-db-demo/add_user.py newperson@example.com "New Person"
```
Then verify:
```bash
sqlite3 sql-db-demo/demo.db "SELECT id, name, email FROM users ORDER BY id DESC LIMIT 5;"
```

### Add a post
After running migrations (see below) you can set a category:
```bash
python3 sql-db-demo/add_post.py 1 "My Title" "Post body here" tutorial
```
Verify:
```bash
sqlite3 sql-db-demo/demo.db "SELECT id, user_id, title, category FROM posts ORDER BY id DESC LIMIT 5;"
```

### Inspect the database (optional)
Install `sqlite3` CLI if needed and run:
```bash
sqlite3 sql-db-demo/demo.db \
  "SELECT name, email FROM users;"
```
Or enter interactive mode:
```bash
sqlite3 sql-db-demo/demo.db
.tables
.schema users
SELECT * FROM posts;
.quit
```

### Run example queries
- All posts with author names:
```sql
SELECT p.id, u.name AS author, p.title, p.created_at
FROM posts p
JOIN users u ON u.id = p.user_id
ORDER BY p.created_at DESC;
```

- Insert a new user and post:
```sql
INSERT INTO users (email, name) VALUES ('charlie@example.com', 'Charlie');
INSERT INTO posts (user_id, title, body) VALUES (3, 'New Post', 'Hello from Charlie');
```

If you only know the email/name and want the new id:
```sql
INSERT INTO users (email, name) VALUES ('dana@example.com', 'Dana');
SELECT last_insert_rowid();
```

## Choosing a Database Engine
- SQLite: Easiest to start; single file; great for local dev and small apps.
- PostgreSQL/MySQL: Network server, powerful features, concurrency; best for production.

If you want Postgres next, I can add a `docker-compose.yml`, migrations, and a Python/Node sample.

## Changing the Schema (Migrations)
To add a column (example: `category` on `posts`), we created a migration file `migrations/001_add_category_to_posts.sql`:
```sql
ALTER TABLE posts ADD COLUMN category TEXT NOT NULL DEFAULT 'general';
```
Apply migrations:
```bash
python3 sql-db-demo/apply_migrations.py
```
This tracks applied migrations in `_migrations` table.

### Adding Rows vs Altering Schema
- Add row: `INSERT INTO users (email, name) VALUES ('dana@example.com','Dana');`
- Add column: `ALTER TABLE posts ADD COLUMN category TEXT NOT NULL DEFAULT 'general';`
- Add table: create new `CREATE TABLE ...` statement (prefer migration file).

Need an example for removing/renaming columns (requires table rebuild in SQLite)? Ask and I can scaffold it.
