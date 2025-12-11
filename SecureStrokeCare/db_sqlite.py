import sqlite3
from typing import Optional
from config import SQLITE_DB_PATH

def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(SQLITE_DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_sqlite_db() -> None:
    conn = get_connection()
    cur = conn.cursor()

    # Users table (RBAC)
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT,
            role TEXT NOT NULL DEFAULT 'user',
            password_hash TEXT NOT NULL
        )
        """
    )

    # Admin mapping
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
        """
    )

    conn.commit()
    conn.close()

def get_user_by_username(username: str) -> Optional[sqlite3.Row]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    conn.close()
    return row

def create_user(username: str, email: str, role: str, password_hash: str) -> int:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO users (username, email, role, password_hash) VALUES (?, ?, ?, ?)",
        (username, email, role, password_hash),
    )
    conn.commit()
    user_id = cur.lastrowid
    conn.close()
    return user_id

def create_default_admin() -> None:
    """
    Ensure there is at least one admin user.
    Username: admin
    Password: AdminPass123! (you can change it later)
    """
    import bcrypt

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT u.id FROM users u WHERE u.username = 'admin'")
    existing = cur.fetchone()
    if existing:
        conn.close()
        return

    password = "AdminPass123!"
    pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    cur.execute(
        "INSERT INTO users (username, email, role, password_hash) VALUES (?, ?, ?, ?)",
        ("admin", "admin@example.com", "admin", pw_hash),
    )
    user_id = cur.lastrowid
    cur.execute("INSERT INTO admins (user_id) VALUES (?)", (user_id,))
    conn.commit()
    conn.close()
