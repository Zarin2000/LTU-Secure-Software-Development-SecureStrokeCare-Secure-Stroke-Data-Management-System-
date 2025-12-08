"""
security_logging.py
--------------------
Centralised logging service for SecureStrokeCare.

This module provides a clean, modular interface to log
security-sensitive events into MongoDB.

It wraps db_mongo.insert_log() but enforces consistent structure,
making the logging system easier to extend and audit.

This separation of concerns follows the modular design principles
from Week 8 secure software engineering.
"""

from datetime import datetime
from flask import session
from db_mongo import logs_collection


def _get_actor():
    """
    Safely get the currently logged-in user identity.
    Returns None if no user is logged in.
    """
    return session.get("username")


def log_event(action: str, details: dict | None = None):
    """
    Log a security event to MongoDB.

    Parameters:
        action (str): A short code describing the event. Examples:
            LOGIN_SUCCESS, LOGIN_FAILED, LOGOUT,
            CREATE_PATIENT, UPDATE_PATIENT, DELETE_PATIENT,
            VIEW_PATIENT_LIST, VIEW_PATIENT_DETAIL
        details (dict): Optional additional context for the event.

    The logs adhere to the structure recommended in Week 8
    lectures/labs: {action, actor, details, timestamp}.
    """

    log_doc = {
        "action": action,
        "actor": _get_actor(),    # None allowed for failed login attempts
        "details": details or {},
        "timestamp": datetime.utcnow()
    }

    logs_collection.insert_one(log_doc)
    return True


# Convenience wrappers --------------------------------------------------


def log_login_success(username):
    logs_collection.insert_one({
        "action": "LOGIN_SUCCESS",
        "actor": username,
        "details": {},
        "timestamp": datetime.utcnow()
    })


def log_login_failed(username):
    logs_collection.insert_one({
        "action": "LOGIN_FAILED",
        "actor": None,
        "details": {"username": username},
        "timestamp": datetime.utcnow()
    })


def log_logout(username):
    logs_collection.insert_one({
        "action": "LOGOUT",
        "actor": username,
        "details": {},
        "timestamp": datetime.utcnow()
    })


def log_patient_update(patient_id, changes):
    log_event("UPDATE_PATIENT", {"patient_id": patient_id, "changes": changes})


def log_patient_delete(patient_id):
    log_event("DELETE_PATIENT", {"patient_id": patient_id})


def log_patient_view(patient_id):
    log_event("VIEW_PATIENT_DETAIL", {"patient_id": patient_id})


def log_patient_list_view():
    log_event("VIEW_PATIENT_LIST")
