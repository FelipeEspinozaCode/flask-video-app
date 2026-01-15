from flask import Flask, render_template, request
from routes.auth_routes import auth_bp
from routes.main_routes import main_bp
from routes.profile import profile_bp
from routes.video_routes import video_bp
from config import setup_logger
import logging
import os

app = Flask(__name__)
app.secret_key = "tu_clave_secreta"

# ==============================
# Logging
# ==============================
setup_logger()
logging.info("Servidor Flask iniciado")

@app.before_request
def log_request():
    logging.info(f"{request.method} {request.path}")

# ==============================
# Registrar Blueprints
# ==============================
app.register_blueprint(auth_bp)
app.register_blueprint(main_bp)
app.register_blueprint(profile_bp)
app.register_blueprint(video_bp)

# ==============================
# Crear carpetas necesarias
# ==============================
os.makedirs("static/uploads/profiles", exist_ok=True)
os.makedirs("static/uploads/covers", exist_ok=True)
os.makedirs("static/uploads/videos", exist_ok=True)

# ==============================
# Manejo de errores
# ==============================
@app.errorhandler(404)
def not_found(e):
    return render_template("errors/404.html"), 404

@app.errorhandler(405)
def method_not_allowed(e):
    return render_template("errors/405.html"), 405

# ==============================
# Run
# ==============================
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
