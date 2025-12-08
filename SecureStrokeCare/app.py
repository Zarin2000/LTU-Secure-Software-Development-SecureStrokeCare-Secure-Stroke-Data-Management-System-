from flask import Flask, render_template
from bootstrap import bootstrap_once
from config import SECRET_KEY

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = SECRET_KEY

    bootstrap_once()

    from auth_routes import auth_bp
    from stroke_routes import stroke_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(stroke_bp)

    @app.route("/")
    def home():
        return render_template("home.html")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
