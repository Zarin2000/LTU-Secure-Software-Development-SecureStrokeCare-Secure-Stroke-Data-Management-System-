import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

SECRET_KEY = os.environ.get("FLASK_SECRET_KEY", "zarin-change-me!")
SQLITE_DB_PATH = BASE_DIR / "users.db"
MONGO_URI = os.environ.get("MONGO_URI")
MONGO_DB_NAME = "stroke_db"

