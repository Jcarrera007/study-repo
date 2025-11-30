-- Seed sample data
INSERT INTO users (email, name) VALUES
  ('alice@example.com', 'Alice'),
  ('bob@example.com', 'Bob'),
  ('charlie@example.com', 'Charlie');

INSERT INTO posts (user_id, title, body) VALUES
  (1, 'Hello World', 'My first post!'),
  (2, 'Thoughts', 'Sharing some thoughts...'),
  (1, 'SQLite Tips', 'Use transactions for speed.');
