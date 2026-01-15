import sqlite3
import bcrypt
import os

DB_NAME = os.path.join(os.path.abspath(os.path.dirname(__file__)), "database.db")

def crear_usuario(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    cursor.execute(
        "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
        (username, hashed)
    )

    if cursor.rowcount == 0:
        print("⚠️ Usuario ya existe")
    else:
        print(f"✅ Usuario '{username}' creado correctamente")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    print("=== CREAR USUARIO ===")
    username = input("Usuario: ").strip()
    password = input("Password: ").strip()

    crear_usuario(username, password)
