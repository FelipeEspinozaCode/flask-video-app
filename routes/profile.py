from flask import Blueprint, request, redirect, url_for, session
import os

profile_bp = Blueprint("profile", __name__)

PROFILE_FOLDER = "static/uploads/profiles"
COVER_FOLDER = "static/uploads/covers"

@profile_bp.route("/subir-perfil", methods=["POST"])
def subir_perfil():
    if "user" not in session:
        return redirect(url_for("auth.login"))

    file = request.files.get("perfil")
    if not file or file.filename == "":
        return redirect(url_for("main.dashboard"))

    file.save(os.path.join(PROFILE_FOLDER, f"{session['user']}.png"))
    return redirect(url_for("main.dashboard"))

@profile_bp.route("/subir-portada", methods=["POST"])
def subir_portada():
    if "user" not in session:
        return redirect(url_for("auth.login"))

    file = request.files.get("portada")
    if not file or file.filename == "":
        return redirect(url_for("main.dashboard"))

    file.save(os.path.join(COVER_FOLDER, f"{session['user']}.jpg"))
    return redirect(url_for("main.dashboard"))
