from flask import Flask, render_template
from SecureStrokeCare.bootstrap import bootstrap_once
from SecureStrokeCare.config import SECRET_KEY
from SecureStrokeCare.auth_routes import auth_bp
from SecureStrokeCare.stroke_routes import stroke_bp
from SecureStrokeCare.admin_routes import admin_bp

def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = SECRET_KEY

    # DB + admin bootstrapping
    bootstrap_once()

    # Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(stroke_bp)
    app.register_blueprint(admin_bp)

    @app.route("/")
    def home():
        return render_template("home.html")

    return app

if __name__ == "__main__":
    flask_app = create_app()
    flask_app.run(debug=False)
