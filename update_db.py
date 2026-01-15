import sqlite3
import os

DB_NAME = os.path.join(os.path.abspath(os.path.dirname(__file__)), "database.db")
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

# Columna para foto de perfil
try:
    cursor.execute("ALTER TABLE users ADD COLUMN profile_image TEXT DEFAULT 'default.png'")
    print("Columna profile_image creada correctamente")
except sqlite3.OperationalError:
    print("Columna profile_image ya existe")

# Columna para portada
try:
    cursor.execute("ALTER TABLE users ADD COLUMN cover_image TEXT DEFAULT 'default_cover.jpg'")
    print("Columna cover_image creada correctamente")
except sqlite3.OperationalError:
    print("Columna cover_image ya existe")

conn.commit()
conn.close()
