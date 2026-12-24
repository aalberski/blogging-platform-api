import sqlite3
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

    def create_post(self, post: Post | None = None):
        return "testing this out"

BlogDatabase = BlogDB("test.db")