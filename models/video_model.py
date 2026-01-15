import sqlite3

DB_NAME = "database.db"


def obtener_videos_por_usuario(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT filename
        FROM videos
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        (user_id,)
    )

    rows = cursor.fetchall()
    conn.close()

    # 🔑 DEVOLVEMOS SOLO STRINGS (filenames)
    return [row[0] for row in rows]


def guardar_video(user_id, titulo, descripcion, filename):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO videos (user_id, titulo, descripcion, filename)
        VALUES (?, ?, ?, ?)
        """,
        (user_id, titulo, descripcion, filename)
    )

    conn.commit()
    conn.close()
