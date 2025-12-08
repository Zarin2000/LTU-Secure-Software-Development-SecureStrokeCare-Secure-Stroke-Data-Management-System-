from pymongo import MongoClient
from datetime import datetime
from config import MONGO_URI, MONGO_DB_NAME

# Connect to MongoDB
client = MongoClient(MONGO_URI)
mongo_db = client[MONGO_DB_NAME]

# Collections
stroke_collection = mongo_db["stroke_records"]
logs_collection = mongo_db["logs"]


def insert_stroke_records(records):
    if not records:
        return 0
    result = stroke_collection.insert_many(records)
    return len(result.inserted_ids)


def get_all_patients():
    return list(stroke_collection.find())


def get_patient_by_id(pid):
    return stroke_collection.find_one({"id": pid})


def update_patient(pid, update_data):
    return stroke_collection.update_one({"id": pid}, {"$set": update_data})


def delete_patient(pid):
    return stroke_collection.delete_one({"id": pid})


def insert_log(action, actor=None, details=None):
    log_doc = {
        "action": action,
        "actor": actor,
        "details": details or {},
        "timestamp": datetime.utcnow()
    }
    logs_collection.insert_one(log_doc)
