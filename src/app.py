from flask import Flask,redirect
from flask_cors import CORS

from config import Config
from database.db import db

from routes.clients import clients_bp
from routes.policies import policies_bp
from routes.managements import managements_bp

app = Flask(__name__, static_folder="frontend", static_url_path="")

app.config.from_object(Config)

CORS(app)

db.init_app(app)

# Registrar blueprints
app.register_blueprint(clients_bp)
app.register_blueprint(policies_bp)
app.register_blueprint(managements_bp)

# Crear tablas automáticamente
with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return redirect("/dashboard")


@app.route("/dashboard")
def dashboard():
    return app.send_static_file("index.html")


if __name__ == "__main__":
    app.run(debug=True)
