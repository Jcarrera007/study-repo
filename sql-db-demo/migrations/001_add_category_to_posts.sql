-- Migration 001: Add category column to posts
ALTER TABLE posts ADD COLUMN category TEXT NOT NULL DEFAULT 'general';
