from typing import Any, Dict
from SecureStrokeCare.db_mongo import insert_log

def _actor(username: str | None) -> str:
    return username or "anonymous"

def log_login_success(username: str) -> None:
    insert_log("LOGIN_SUCCESS", _actor(username), {})

def log_login_failed(username: str | None) -> None:
    insert_log("LOGIN_FAILED", _actor(username), {})

def log_logout(username: str | None) -> None:
    insert_log("LOGOUT", _actor(username), {})

def log_patient_list_view(username: str | None) -> None:
    insert_log("VIEW_PATIENT_LIST", _actor(username), {})

def log_patient_view(username: str | None, patient_id: int) -> None:
    insert_log("VIEW_PATIENT_DETAIL", _actor(username), {"patient_id": patient_id})

def log_patient_update(username: str | None, patient_id: int, changes: Dict[str, Any]) -> None:
    insert_log("UPDATE_PATIENT", _actor(username), {"patient_id": patient_id, "changes": changes})

def log_patient_delete(username: str | None, patient_id: int) -> None:
    insert_log("DELETE_PATIENT", _actor(username), {"patient_id": patient_id})
