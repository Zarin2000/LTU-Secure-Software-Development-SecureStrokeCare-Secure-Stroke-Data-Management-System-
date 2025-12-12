from typing import Any, Dict, List, Optional
from datetime import datetime
from pymongo import MongoClient
from SecureStrokeCare.config import MONGO_URI, MONGO_DB_NAME

if MONGO_URI is None:
    raise ValueError("MONGO_URI must be configured in .env")

client = MongoClient(MONGO_URI)
mongo_db = client[str(MONGO_DB_NAME)]  # str() avoids Pylance 'str | None' complaint

stroke_collection = mongo_db["stroke_records"]
logs_collection = mongo_db["logs"]

def insert_stroke_records(records: List[Dict[str, Any]]) -> None:
    if records:
        stroke_collection.insert_many(records)

def find_patients(filters: Dict[str, Any]) -> List[Dict[str, Any]]:
    return list(stroke_collection.find(filters).sort("id", 1))

def find_patient_by_id(pid: int) -> Optional[Dict[str, Any]]:
    return stroke_collection.find_one({"id": pid})

def update_patient(pid: int, updates: Dict[str, Any]) -> None:
    stroke_collection.update_one({"id": pid}, {"$set": updates})

def delete_patient(pid: int) -> None:
    stroke_collection.delete_one({"id": pid})

def insert_log(action: str, actor: str, details: Dict[str, Any] | None = None) -> None:
    doc = {
        "action": action,
        "actor": actor,
        "timestamp": datetime.utcnow(),
        "details": details or {},
    }
    logs_collection.insert_one(doc)

def get_recent_logs(limit: int = 100) -> List[Dict[str, Any]]:
    return list(logs_collection.find().sort("timestamp", -1).limit(limit))
