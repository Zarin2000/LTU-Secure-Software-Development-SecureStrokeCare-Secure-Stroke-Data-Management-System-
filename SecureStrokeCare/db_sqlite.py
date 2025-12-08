import sqlite3
from config import SQLITE_DB_PATH
import bcrypt

def get_connection():
    conn = sqlite3.connect(SQLITE_DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_sqlite_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        email TEXT,
        role TEXT NOT NULL DEFAULT 'user',
        password_hash TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS admins (
        user_id INTEGER NOT NULL UNIQUE,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    conn.close()

def create_default_admin():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id FROM users WHERE username = ?", ("admin",))
    existing = cur.fetchone()
    if existing:
        return

    password = "AdminPass123!"
    pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    cur.execute(
        "INSERT INTO users (username, email, role, password_hash) VALUES (?, ?, ?, ?)",
        ("admin", "admin@example.com", "admin", pw_hash)
    )
    user_id = cur.lastrowid
    cur.execute("INSERT INTO admins (user_id) VALUES (?)", (user_id,))
    conn.commit()
    conn.close()
