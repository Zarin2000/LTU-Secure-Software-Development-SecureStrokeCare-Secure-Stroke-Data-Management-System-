import json
from pathlib import Path
from SecureStrokeCare.db_mongo import insert_stroke_records

BASE_DIR = Path(__file__).resolve().parent
json_path = BASE_DIR / "clean_stroke_records.json"

with json_path.open() as f:
    data = json.load(f)

count = insert_stroke_records(data)
print("Imported", count, "stroke records into MongoDB")
