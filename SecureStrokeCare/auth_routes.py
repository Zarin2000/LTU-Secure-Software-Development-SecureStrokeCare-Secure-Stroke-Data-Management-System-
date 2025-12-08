from flask import Blueprint, render_template, request, redirect, url_for, flash, session
import bcrypt
from db_sqlite import get_connection
from db_mongo import insert_log
from decorators import login_required

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        # basic validation
        if not username or not password:
            flash("Username and password are required.", "danger")
            return render_template("register.html")

        if password != confirm:
            flash("Passwords do not match.", "danger")
            return render_template("register.html")

        if len(password) < 8:
            flash("Password must be at least 8 characters.", "danger")
            return render_template("register.html")

        pw_hash = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO users (username, email, role, password_hash) VALUES (?, ?, ?, ?)",
                (username, email, "user", pw_hash)
            )
            conn.commit()
            conn.close()
            flash("Registration successful. You can now log in.", "success")
            return redirect(url_for("auth.login"))
        except Exception as e:
            flash(f"Registration failed: {e}", "danger")
            return render_template("register.html")

    return render_template("register.html")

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
            insert_log("LOGIN_FAILED", None, {"username": username})
            return render_template("login.html")

        if bcrypt.checkpw(password.encode("utf-8"), user["password_hash"].encode("utf-8")):
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            insert_log("LOGIN_SUCCESS", user["username"], {})
            flash("Logged in successfully.", "success")
            return redirect(url_for("home"))
        else:
            flash("Invalid username or password.", "danger")
            insert_log("LOGIN_FAILED", None, {"username": username})
            return render_template("login.html")

    return render_template("login.html")

@auth_bp.route("/logout")
@login_required
def logout():
    username = session.get("username")
    session.clear()
    insert_log("LOGOUT", username, {})
    flash("You have been logged out.", "info")
    return redirect(url_for("home"))
