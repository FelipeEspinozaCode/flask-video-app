from flask import Blueprint, render_template, session, url_for, redirect
import os
import sqlite3
from utils.helpers import login_required
from models.video_model import obtener_videos_por_usuario

main_bp = Blueprint("main", __name__)
DB_NAME = "database.db"


@main_bp.route("/")
def index():
    if "user" in session:
        return redirect(url_for("main.dashboard"))
    return redirect(url_for("auth.login"))


@main_bp.route("/dashboard")
@login_required
def dashboard():
    username = session["user"]

    profile_img = url_for('static', filename=f'uploads/profiles/{username}.png')
    cover_img = url_for('static', filename=f'uploads/covers/{username}.jpg')

    if not os.path.exists(os.path.join('static/uploads/profiles', f'{username}.png')):
        profile_img = url_for('static', filename='uploads/profiles/default.png')

    if not os.path.exists(os.path.join('static/uploads/covers', f'{username}.jpg')):
        cover_img = url_for('static', filename='uploads/covers/default.jpg')

    # Obtener user_id
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id FROM users WHERE username = ?",
        (username,)
    )
    row = cursor.fetchone()
    conn.close()

    videos = []
    if row:
        user_id = row[0]
        videos = obtener_videos_por_usuario(user_id)

    return render_template(
        "dashboard.html",
        user=username,
        profile_img=profile_img,
        cover_img=cover_img,
        videos=videos
    )
