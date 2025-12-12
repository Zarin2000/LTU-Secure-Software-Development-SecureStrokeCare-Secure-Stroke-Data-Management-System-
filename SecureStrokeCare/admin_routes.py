from flask import Blueprint, render_template
from SecureStrokeCare.decorators import admin_required
from SecureStrokeCare.db_sqlite import get_connection
from SecureStrokeCare.db_mongo import get_recent_logs

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.route("/")
@admin_required
def dashboard():
    return render_template("admin_dashboard.html")

@admin_bp.route("/users")
@admin_required
def view_users():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, username, email, role FROM users ORDER BY id")
    users = cur.fetchall()
    conn.close()
    return render_template("admin_users.html", users=users)

@admin_bp.route("/logs")
@admin_required
def view_logs():
    logs = get_recent_logs(200)
    return render_template("admin_logs.html", logs=logs)
