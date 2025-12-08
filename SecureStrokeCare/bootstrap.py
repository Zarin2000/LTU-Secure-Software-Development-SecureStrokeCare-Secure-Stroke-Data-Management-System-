from dotenv import load_dotenv
from db_sqlite import init_sqlite_db, create_default_admin

def bootstrap_once():
    load_dotenv()
    init_sqlite_db()
    create_default_admin()
