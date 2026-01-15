import sqlite3
import bcrypt
import os

DB_NAME = os.path.join(os.path.abspath(os.path.dirname(__file__)), "database.db")

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# ======================
# TABLA USERS
# ======================
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password BLOB NOT NULL
)
""")

# ======================
# COLUMNAS ADICIONALES
# ======================
try:
    cursor.execute("ALTER TABLE users ADD COLUMN profile_image TEXT DEFAULT 'default.png'")
except sqlite3.OperationalError:
    pass

try:
    cursor.execute("ALTER TABLE users ADD COLUMN cover_image TEXT DEFAULT 'default_cover.jpg'")
except sqlite3.OperationalError:
    pass

try:
    cursor.execute("ALTER TABLE users ADD COLUMN failed_attempts INTEGER DEFAULT 0")
except sqlite3.OperationalError:
    pass

try:
    cursor.execute("ALTER TABLE users ADD COLUMN is_blocked INTEGER DEFAULT 0")
except sqlite3.OperationalError:
    pass

try:
    cursor.execute("ALTER TABLE users ADD COLUMN last_login TIMESTAMP")
except sqlite3.OperationalError:
    pass

# ======================
# USUARIO ADMIN
# ======================
username = "admin"
password = "1234"
hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

cursor.execute(
    "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
    (username, hashed)
)
cursor.execute(
    "UPDATE users SET password = ? WHERE username = ?",
    (hashed, username)
)

conn.commit()
conn.close()

print("Base de datos lista con seguridad de login")
