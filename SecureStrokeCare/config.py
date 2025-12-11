import os
from dotenv import load_dotenv

load_dotenv()

# Flask secret key for sessions
SECRET_KEY: str = os.getenv("SECRET_KEY", "CHANGE_ME_IN_PRODUCTION")

# SQLite path (local file DB for users/admins)
SQLITE_DB_PATH: str = os.getenv("SQLITE_DB_PATH", "stroke_users.db")

# MongoDB configuration (for stroke records + logs)
MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "stroke_db")

if MONGO_URI is None:
    raise ValueError("MONGO_URI is missing in .env – please set it.")
