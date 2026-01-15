import sqlite3

DB_NAME = "database.db"

def column_exists(cursor, table, column):
    cursor.execute(f"PRAGMA table_info({table})")
    columns = [row[1] for row in cursor.fetchall()]
    return column in columns


def migrate():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    if column_exists(cursor, "videos", "user_id"):
        print("La columna user_id ya existe. No se requiere migración.")
        conn.close()
        return

    print("Agregando columna user_id a la tabla videos...")
    cursor.execute("ALTER TABLE videos ADD COLUMN user_id INTEGER")

    conn.commit()
    conn.close()
    print("Migración completada correctamente.")


if __name__ == "__main__":
    migrate()
