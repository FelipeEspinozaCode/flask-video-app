from flask import Blueprint, render_template, request, redirect, session, url_for
import sqlite3
import os
import bcrypt
import logging
import re
from config import BCRYPT_ROUNDS

auth_bp = Blueprint("auth", __name__)

DB_NAME = os.path.join(
    os.path.abspath(os.path.dirname(__file__)),
    "..",
    "database.db"
)

MAX_INTENTOS = 3


def password_fuerte(password: str) -> bool:
    """
    Mínimo 8 caracteres, una mayúscula, una minúscula y un número
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    return True


@auth_bp.route("/", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, password, failed_attempts, is_blocked FROM users WHERE username = ?",
            (username,)
        )
        user = cursor.fetchone()

        if not user:
            logging.warning(f"Login fallido (usuario no existe): {username}")
            conn.close()
            return render_template("login.html", error="Credenciales inválidas")

        user_id, hashed_pw, failed_attempts, is_blocked = user

        if is_blocked:
            logging.warning(f"Usuario bloqueado intenta login: {username}")
            conn.close()
            return render_template("login.html", error="Cuenta bloqueada temporalmente")

        if bcrypt.checkpw(password.encode(), hashed_pw):
            cursor.execute(
                """
                UPDATE users
                SET failed_attempts = 0,
                    last_login = CURRENT_TIMESTAMP
                WHERE id = ?
                """,
                (user_id,)
            )
            conn.commit()
            conn.close()

            session["user"] = username
            logging.info(f"Login exitoso: {username}")
            return redirect(url_for("main.dashboard"))

        failed_attempts += 1

        if failed_attempts >= MAX_INTENTOS:
            cursor.execute(
                """
                UPDATE users
                SET failed_attempts = ?, is_blocked = 1
                WHERE id = ?
                """,
                (failed_attempts, user_id)
            )
            logging.error(f"Usuario bloqueado por intentos fallidos: {username}")
            error = "Cuenta bloqueada temporalmente"
        else:
            cursor.execute(
                "UPDATE users SET failed_attempts = ? WHERE id = ?",
                (failed_attempts, user_id)
            )
            logging.warning(f"Login fallido ({failed_attempts}): {username}")
            error = "Credenciales inválidas"

        conn.commit()
        conn.close()

    return render_template("login.html", error=error)


# ======================
# REGISTRO DE USUARIOS
# ======================
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    error = None

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if not username or not password:
            error = "Todos los campos son obligatorios"
            return render_template("register.html", error=error)

        if not password_fuerte(password):
            error = (
                "La contraseña debe tener al menos 8 caracteres, "
                "una mayúscula, una minúscula y un número"
            )
            return render_template("register.html", error=error)

        hashed = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt(BCRYPT_ROUNDS)
        )

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, hashed)
            )
            conn.commit()
            logging.info(f"Usuario registrado: {username}")
            return redirect(url_for("auth.login"))

        except sqlite3.IntegrityError:
            error = "El usuario ya existe"

        finally:
            conn.close()

    return render_template("register.html", error=error)


@auth_bp.route("/logout")
def logout():
    user = session.pop("user", None)
    if user:
        logging.info(f"Logout: {user}")
    return redirect(url_for("auth.login"))
