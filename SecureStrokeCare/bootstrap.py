from dotenv import load_dotenv
from SecureStrokeCare.db_sqlite import init_sqlite_db, create_default_admin

def bootstrap_once() -> None:
    """
    Load environment variables, initialise SQLite DB,
    and ensure a default admin user exists.
    """
    load_dotenv()
    init_sqlite_db()
    create_default_admin()
