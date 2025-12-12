import sqlite3
from typing import Optional
from SecureStrokeCare.config import SQLITE_DB_PATH


def get_connection() -> sqlite3.Connection:
    """Create and return a SQLite database connection."""
    conn = sqlite3.connect(SQLITE_DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_sqlite_db() -> None:
    """Initialize all required SQLite tables."""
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

    # Admin mapping table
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
    """Fetch a user row by username."""
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM users WHERE username = ?", (username,))
    row = cur.fetchone()

    conn.close()
    return row


def create_user(username: str, email: str, role: str, password_hash: str) -> int:
    """
    Insert a new user and return the new user's ID.
    Always returns an integer (never None).
    """
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO users (username, email, role, password_hash) VALUES (?, ?, ?, ?)",
        (username, email, role, password_hash),
    )
    conn.commit()

    user_id = cur.lastrowid  # Could be None in some corner cases
    conn.close()

    # Guarantee integer return to satisfy type checkers and test suite
    return int(user_id or 0)


def create_default_admin() -> None:
    """
    Ensure a default admin exists.
    Username: admin
    Password: AdminPass123! (can be changed later)
    """
    import bcrypt

    conn = get_connection()
    cur = conn.cursor()

    # Check whether an admin user already exists
    cur.execute("SELECT u.id FROM users u WHERE u.username = 'admin'")
    existing = cur.fetchone()
    if existing:
        conn.close()
        return

    # Create admin password hash
    password = "AdminPass123!"
    pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    # Insert admin user
    cur.execute(
        "INSERT INTO users (username, email, role, password_hash) VALUES (?, ?, ?, ?)",
        ("admin", "admin@example.com", "admin", pw_hash),
    )
    user_id = cur.lastrowid or 0

    # Insert into admins table
    cur.execute("INSERT INTO admins (user_id) VALUES (?)", (user_id,))
    conn.commit()
    conn.close()
