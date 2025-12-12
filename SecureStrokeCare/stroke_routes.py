"""
Routes for listing and managing stroke patients (MongoDB).
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from SecureStrokeCare.decorators import login_required, admin_required
from SecureStrokeCare.db_mongo import find_patients, find_patient_by_id, update_patient, delete_patient
from SecureStrokeCare.security_logging import (
    log_patient_list_view,
    log_patient_view,
    log_patient_update,
    log_patient_delete,
)

stroke_bp = Blueprint("stroke", __name__, url_prefix="/patients")

@stroke_bp.route("/")
@login_required
def list_patients():
    filters = {}
    stroke_flag = (request.args.get("stroke") or "").strip()
    gender = (request.args.get("gender") or "").strip()
    smoking = (request.args.get("smoking_status") or "").strip()

    if stroke_flag in ("0", "1"):
        filters["stroke"] = int(stroke_flag)
    if gender:
        filters["gender"] = gender
    if smoking:
        filters["smoking_status"] = smoking

    sort_age = (request.args.get("sort_age") or "").strip()
    patients = find_patients(filters)

    if sort_age == "asc":
        patients.sort(key=lambda p: p.get("age", 0))
    elif sort_age == "desc":
        patients.sort(key=lambda p: p.get("age", 0), reverse=True)

    log_patient_list_view(session.get("username"))
    return render_template("stroke_list.html", patients=patients)

@stroke_bp.route("/<int:pid>")
@login_required
def patient_detail(pid: int):
    patient = find_patient_by_id(pid)
    if not patient:
        flash("Patient not found.", "warning")
        return redirect(url_for("stroke.list_patients"))

    log_patient_view(session.get("username"), pid)
    return render_template("stroke_detail.html", patient=patient)

@stroke_bp.route("/<int:pid>/edit", methods=["GET", "POST"])
@admin_required
def patient_edit(pid: int):
    patient = find_patient_by_id(pid)
    if not patient:
        flash("Patient not found.", "warning")
        return redirect(url_for("stroke.list_patients"))

    if request.method == "GET":
        return render_template("stroke_edit.html", patient=patient)

    updates = {
        "age": float(request.form.get("age") or patient.get("age", 0)),
        "bmi": float(request.form.get("bmi") or patient.get("bmi", 0)),
        "hypertension": int(request.form.get("hypertension") or patient.get("hypertension", 0)),
        "heart_disease": int(request.form.get("heart_disease") or patient.get("heart_disease", 0)),
    }

    update_patient(pid, updates)
    log_patient_update(session.get("username"), pid, updates)
    flash("Patient updated successfully.", "success")
    return redirect(url_for("stroke.patient_detail", pid=pid))

@stroke_bp.route("/<int:pid>/delete", methods=["POST"])
@admin_required
def patient_delete(pid: int):
    delete_patient(pid)
    log_patient_delete(session.get("username"), pid)
    flash("Patient deleted.", "info")
    return redirect(url_for("stroke.list_patients"))
