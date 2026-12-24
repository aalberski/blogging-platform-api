import sqlite3
from datetime import datetime
import json
from .models import Post

class BlogDB:
    def __init__(self, path: str):
        self.conn = sqlite3.connect(path)
        self.create_table()

    def create_table(self):
        with self.conn:
            self.conn.execute(
                """CREATE TABLE IF NOT EXISTS posts(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    content TEXT,
                    category TEXT,
                    tags TEXT,
                    createdAt TEXT,
                    updatedAt TEXT
                )
                """
            )

    def create_post(self, post: Post):
        timestamp = datetime.now().isoformat()

        with self.conn:
            cursor = self.conn.execute(
                """INSERT INTO posts
                (title, content, category, tags, createdAt, updatedAt)
                values(?, ?, ?, ?, ? , ?)
                """,
                (post.title, post.content, post.category, json.dumps(post.tags), timestamp, timestamp)
            )

        return {
            "id": cursor.lastrowid,
            **post.model_dump(),
            "createdAt": timestamp,
            "updatedAt": timestamp
        }

    def update_post(self, post_id: int, post: Post):
        timestamp = datetime.now().isoformat()

        with self.conn:
            cursor = self.conn.execute(
                """UPDATE posts SET
                title = ?,
                content = ?,
                category = ?,
                tags = ?,
                updatedAt = ?
                WHERE id = ?
                """,
                (post.title, post.content, post.category, json.dumps(post.tags), timestamp, post_id, )
            )

        return {
            "id": cursor.lastrowid,
            **post.model_dump(),
            "createdAt": timestamp,
            "updatedAt": timestamp
        }

    def delete_post(self, post_id: int):
        with self.conn:
            self.conn.execute("DELETE FROM posts WHERE id = ?", (post_id,))
        return {"id": post_id}

    def get_post(self, post_id: int):
        with self.conn:
            cursor = self.conn.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
        return cursor.fetchone()

    def get_posts(self, term: str | None):
        with self.conn:
            if term:
                cursor = self.conn.execute(
                            """ SELECT * FROM posts
                            WHERE id LIKE ?
                            OR title LIKE ?
                            OR content LIKE ?
                            OR tags LIKE ?
                            """,
                            (term, term, term, term)
                            )
            else:
                cursor = self.conn.execute("SELECT * FROM posts")
        return cursor.fetchall()


BlogDatabase = BlogDB("test.db")