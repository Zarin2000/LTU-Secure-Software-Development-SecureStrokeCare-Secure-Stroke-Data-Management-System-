"""
Authentication and session management.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
import bcrypt
from SecureStrokeCare.db_sqlite import get_connection, get_user_by_username, create_user
from SecureStrokeCare.decorators import login_required
from SecureStrokeCare.security_logging import log_login_success, log_login_failed, log_logout

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")

    username = (request.form.get("username") or "").strip()
    email = (request.form.get("email") or "").strip()
    password = (request.form.get("password") or "").strip()
    confirm = (request.form.get("confirm_password") or "").strip()

    if not username or not password:
        flash("Username and password cannot be empty.", "danger")
        return render_template("register.html")

    if password != confirm:
        flash("Passwords do not match.", "danger")
        return render_template("register.html")

    if len(password) < 8:
        flash("Password must be at least 8 characters long.", "danger")
        return render_template("register.html")

    if get_user_by_username(username):
        flash("Username already exists.", "danger")
        return render_template("register.html")

    password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    create_user(username=username, email=email, role="user", password_hash=password_hash)

    flash("Registration successful. Please log in.", "success")
    return redirect(url_for("auth.login"))

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    username = (request.form.get("username") or "").strip()
    password = (request.form.get("password") or "").strip()

    if not username or not password:
        flash("Missing username or password.", "danger")
        return render_template("login.html")

    user = get_user_by_username(username)

    if not user:
        log_login_failed(username)
        flash("Invalid username or password.", "danger")
        return render_template("login.html")

    stored_hash = str(user["password_hash"])

    if not bcrypt.checkpw(password.encode("utf-8"), stored_hash.encode("utf-8")):
        log_login_failed(username)
        flash("Invalid username or password.", "danger")
        return render_template("login.html")

    session["user_id"] = int(user["id"])
    session["username"] = str(user["username"])
    session["role"] = str(user["role"])

    log_login_success(username)
    flash("Logged in successfully.", "success")
    return redirect(url_for("home"))

@auth_bp.route("/logout")
@login_required
def logout():
    username = session.get("username")
    session.clear()
    log_logout(username)
    flash("You have been logged out.", "info")
    return redirect(url_for("home"))
