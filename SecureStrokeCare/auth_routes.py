"""
auth_routes.py
--------------
Handles user registration, login, logout and session management.

Uses:
- SQLite (users table)
- bcrypt for password hashing
- security_logging module for audit logs
- RBAC decorators for protected views
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
import bcrypt
from db_sqlite import get_connection
from security_logging import log_login_success, log_login_failed, log_logout
from decorators import login_required

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


# ------------------------------------------------------------
# REGISTER
# ------------------------------------------------------------
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        # ---- Basic Validation ----
        if not username or not password:
            flash("Username and password cannot be empty.", "danger")
            return render_template("register.html")

        if password != confirm:
            flash("Passwords do not match.", "danger")
            return render_template("register.html")

        if len(password) < 8:
            flash("Password must be at least 8 characters long.", "danger")
            return render_template("register.html")

        password_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute(
                "INSERT INTO users (username, email, role, password_hash) VALUES (?, ?, ?, ?)",
                (username, email, "user", password_hash)
            )

            conn.commit()
            conn.close()

            flash("Registration successful! You may now log in.", "success")
            return redirect(url_for("auth.login"))

        except Exception as e:
            flash(f"Registration failed: {e}", "danger")
            return render_template("register.html")

    return render_template("register.html")


# ------------------------------------------------------------
# LOGIN
# ------------------------------------------------------------
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cur.fetchone()
        conn.close()

        if not user:
            flash("Invalid username or password.", "danger")
            log_login_failed(username)
            return render_template("login.html")

        stored_hash = user["password_hash"].encode("utf-8")

        if bcrypt.checkpw(password.encode("utf-8"), stored_hash):
            # Store session
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            log_login_success(user["username"])

            flash("Login successful!", "success")
            return redirect(url_for("home"))
        else:
            flash("Invalid username or password.", "danger")
            log_login_failed(username)
            return render_template("login.html")

    return render_template("login.html")


# ------------------------------------------------------------
# LOGOUT
# ------------------------------------------------------------
@auth_bp.route("/logout")
@login_required
def logout():
    username = session.get("username")
    session.clear()
    log_logout(username)

    flash("You have been logged out.", "info")
    return redirect(url_for("home"))
