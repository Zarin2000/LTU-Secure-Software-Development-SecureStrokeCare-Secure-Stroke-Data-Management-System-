from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from db_mongo import stroke_collection, insert_log, get_all_patients, get_patient_by_id, update_patient, delete_patient
from decorators import login_required, admin_required

stroke_bp = Blueprint("stroke", __name__, url_prefix="/patients")

@stroke_bp.route("/")
@login_required
def list_patients():
    # optional filters: stroke, gender, age range
    query = {}
    stroke_filter = request.args.get("stroke")
    gender = request.args.get("gender")

    if stroke_filter in ("0", "1"):
        query["stroke"] = int(stroke_filter)
    if gender:
        query["gender"] = gender

    patients = list(stroke_collection.find(query).limit(200))
    return render_template("stroke_list.html", patients=patients)

@stroke_bp.route("/<int:pid>")
@login_required
def patient_detail(pid):
    patient = get_patient_by_id(pid)
    if not patient:
        flash("Patient not found.", "warning")
        return redirect(url_for("stroke.list_patients"))
    return render_template("stroke_detail.html", patient=patient)

@stroke_bp.route("/<int:pid>/edit", methods=["GET", "POST"])
@admin_required
def patient_edit(pid):
    patient = get_patient_by_id(pid)
    if not patient:
        flash("Patient not found.", "warning")
        return redirect(url_for("stroke.list_patients"))

    if request.method == "POST":
        try:
            age = float(request.form.get("age"))
            bmi = float(request.form.get("bmi"))
            avg_glucose = float(request.form.get("avg_glucose_level"))
        except (TypeError, ValueError):
            flash("Numeric fields must be valid numbers.", "danger")
            return render_template("stroke_edit.html", patient=patient)

        update_data = {
            "age": age,
            "bmi": bmi,
            "avg_glucose_level": avg_glucose,
            "hypertension": int(request.form.get("hypertension", patient["hypertension"])),
            "heart_disease": int(request.form.get("heart_disease", patient["heart_disease"])),
        }

        update_patient(pid, update_data)
        insert_log("UPDATE_PATIENT", session.get("username"), {"patient_id": pid})
        flash("Patient updated successfully.", "success")
        return redirect(url_for("stroke.patient_detail", pid=pid))

    return render_template("stroke_edit.html", patient=patient)

@stroke_bp.route("/<int:pid>/delete", methods=["POST"])
@admin_required
def patient_delete(pid):
    delete_patient(pid)
    insert_log("DELETE_PATIENT", session.get("username"), {"patient_id": pid})
    flash("Patient deleted.", "info")
    return redirect(url_for("stroke.list_patients"))
