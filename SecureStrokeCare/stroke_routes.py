"""
stroke_routes.py
----------------
Handles patient listing, searching, viewing, editing and deleting.

Uses MongoDB via db_mongo.py for:
- stroke_records
- logging (via security_logging)

Includes admin-only CRUD using RBAC decorators.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from bson.objectid import ObjectId
from decorators import login_required, admin_required
from db_mongo import stroke_collection
from security_logging import (
    log_patient_view,
    log_patient_list_view,
    log_patient_update,
    log_patient_delete
)

stroke_bp = Blueprint("stroke", __name__, url_prefix="/patients")


# ------------------------------------------------------------
# LIST PATIENTS (with optional filters)
# ------------------------------------------------------------
@stroke_bp.route("/")
@login_required
def list_patients():
    log_patient_list_view()

    query = {}
    gender = request.args.get("gender")
    stroke_filter = request.args.get("stroke")

    if gender:
        query["gender"] = gender

    if stroke_filter in ["0", "1"]:
        query["stroke"] = int(stroke_filter)

    patients = list(stroke_collection.find(query).limit(300))  # Limit for safety
    return render_template("stroke_list.html", patients=patients)


# ------------------------------------------------------------
# PATIENT DETAIL VIEW
# ------------------------------------------------------------
@stroke_bp.route("/<int:pid>")
@login_required
def patient_detail(pid):
    patient = stroke_collection.find_one({"id": pid})
    if not patient:
        flash("Patient not found.", "warning")
        return redirect(url_for("stroke.list_patients"))

    log_patient_view(pid)

    return render_template("stroke_detail.html", patient=patient)


# ------------------------------------------------------------
# ADMIN: EDIT PATIENT
# ------------------------------------------------------------
@stroke_bp.route("/<int:pid>/edit", methods=["GET", "POST"])
@admin_required
def patient_edit(pid):
    patient = stroke_collection.find_one({"id": pid})
    if not patient:
        flash("Patient not found.", "warning")
        return redirect(url_for("stroke.list_patients"))

    if request.method == "POST":
        try:
            # Clean & validate numeric fields
            age = float(request.form.get("age"))
            bmi = float(request.form.get("bmi"))
            avg_glucose = float(request.form.get("avg_glucose_level"))
        except:
            flash("Numeric fields must be valid numbers.", "danger")
            return render_template("stroke_edit.html", patient=patient)

        update_data = {
            "age": age,
            "bmi": bmi,
            "avg_glucose_level": avg_glucose,
            "hypertension": int(request.form.get("hypertension", patient["hypertension"])),
            "heart_disease": int(request.form.get("heart_disease", patient["heart_disease"])),
        }

        stroke_collection.update_one({"id": pid}, {"$set": update_data})

        log_patient_update(pid, update_data)

        flash("Patient updated successfully.", "success")
        return redirect(url_for("stroke.patient_detail", pid=pid))

    return render_template("stroke_edit.html", patient=patient)


# ------------------------------------------------------------
# ADMIN: DELETE PATIENT
# ------------------------------------------------------------
@stroke_bp.route("/<int:pid>/delete", methods=["POST"])
@admin_required
def patient_delete(pid):
    stroke_collection.delete_one({"id": pid})
    log_patient_delete(pid)

    flash("Patient deleted.", "info")
    return redirect(url_for("stroke.list_patients"))
