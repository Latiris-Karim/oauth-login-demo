import sqlite3
import os
from hashlib import sha256
from sqlite3 import Error

DB_NAME = os.getenv("DATABASE_NAME", "app.db")


class Database:
    def __init__(self):
        self.connection = None

    def connect(self):
        try:
            if not self.connection:
                self.connection = sqlite3.connect(DB_NAME)
                self.connection.row_factory = sqlite3.Row
            return self.connection
        except Error as e:
            print("Database connection error:", e)
            raise

    def execute_query(self, query, params=None):
        try:
            conn = self.connect()
            cursor = conn.cursor()
            cursor.execute(query, params or [])
            conn.commit()
        except Exception as e:
            print("Error executing query:", e)
            raise

    def fetch_query(self, query, params=None):
        try:
            conn = self.connect()
            cursor = conn.cursor()
            cursor.execute(query, params or [])
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        except Exception as e:
            print("Error fetching query:", e)
            raise

    def close_connection(self):
        if self.connection:
            self.connection.close()
            self.connection = None


def hash_password(password: str) -> str:
    return sha256(password.encode("utf-8")).hexdigest()


def init_db():
    db = Database()

    
    db.execute_query("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT,
        auth_provider TEXT NOT NULL CHECK (auth_provider IN ('local', 'google')),
        google_sub TEXT UNIQUE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)


    db.execute_query("""
    CREATE TABLE IF NOT EXISTS quotes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        author TEXT NOT NULL,
        text TEXT NOT NULL
    );
    """)


    dummy_email = "dummy@example.com"
    dummy_password_hash = hash_password("123456")

    db.execute_query("""
    INSERT OR IGNORE INTO users (email, password_hash, auth_provider)
    VALUES (?, ?, 'local');
    """, (dummy_email, dummy_password_hash))

    dummy_quotes = [
        ("Albert Einstein", "Phantasie ist wichtiger als Wissen."),
        ("Mark Twain", "Gib jedem Tag die Chance, der schönste deines Lebens zu werden."),
        ("Friedrich Nietzsche", "Wer ein Warum zu leben hat, erträgt fast jedes Wie."),
        ("Immanuel Kant", "Habe Mut, dich deines eigenen Verstandes zu bedienen."),
    ]

    for author, text in dummy_quotes:
        db.execute_query("""
        INSERT OR IGNORE INTO quotes (author, text)
        VALUES (?, ?);
        """, (author, text))

    print("Database initialized with dummy user and quotes.")


if __name__ == "__main__":
    init_db()
