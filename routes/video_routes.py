from flask import Blueprint, request, redirect, url_for, session
import os
import sqlite3
from models.video_model import guardar_video

video_bp = Blueprint("video", __name__)

VIDEO_FOLDER = "static/uploads/videos"
DB_NAME = "database.db"


@video_bp.route("/upload", methods=["POST"])
def upload():
    if "user" not in session:
        return redirect(url_for("auth.login"))

    file = request.files.get("archivo")
    if not file or file.filename == "":
        return redirect(url_for("main.dashboard"))

    username = session["user"]

    # Obtener user_id desde la BD
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id FROM users WHERE username = ?",
        (username,)
    )
    user = cursor.fetchone()
    conn.close()

    if not user:
        return redirect(url_for("auth.login"))

    user_id = user[0]

    filename = file.filename
    file.save(os.path.join(VIDEO_FOLDER, filename))

    guardar_video(
        user_id=user_id,
        titulo=filename,
        descripcion=None,
        filename=filename
    )

    return redirect(url_for("main.dashboard"))
