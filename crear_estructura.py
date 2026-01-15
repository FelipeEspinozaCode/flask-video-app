import os
import shutil

# -------------------------------
# Carpeta de recursos donde tienes tus imágenes reales
# -------------------------------
recursos = "recursos"  # crea una carpeta "recursos" en tu proyecto con default.png y default.jpg

# -------------------------------
# Carpetas principales del proyecto
# -------------------------------
carpetas = [
    "routes",
    "models",
    "templates",
    "static/css",
    "static/js",
    "utils",
    "static/uploads/profiles",
    "static/uploads/covers",
    "static/uploads/videos"
]

# -------------------------------
# Archivos principales del proyecto
# -------------------------------
archivos = [
    "routes/__init__.py",
    "routes/auth_routes.py",
    "routes/main_routes.py",
    "routes/profile.py",
    "routes/video_routes.py",
    "models/__init__.py",
    "models/db_model.py",
    "templates/base.html",
    "templates/login.html",
    "templates/register.html",
    "templates/dashboard.html",
    "templates/watch.html",
    "static/css/styles.css",
    "static/js/main.js",
    "utils/helpers.py"
]

# -------------------------------
# Crear carpetas
# -------------------------------
for carpeta in carpetas:
    os.makedirs(carpeta, exist_ok=True)
    print(f"Carpeta creada o ya existía: {carpeta}")

# -------------------------------
# Crear archivos vacíos si no existen
# -------------------------------
for archivo in archivos:
    if not os.path.exists(archivo):
        with open(archivo, "w", encoding="utf-8") as f:
            f.write("")  # puedes añadir contenido inicial si quieres
        print(f"Archivo creado: {archivo}")
    else:
        print(f"Archivo ya existía: {archivo}")

# -------------------------------
# Archivos por defecto para uploads
# -------------------------------
default_profile_dest = "static/uploads/profiles/default.png"
default_cover_dest = "static/uploads/covers/default.jpg"

# Solo copiar si no existen
if not os.path.exists(default_profile_dest):
    shutil.copy(os.path.join(recursos, "default.png"), default_profile_dest)
    print(f"Imagen de perfil por defecto copiada: {default_profile_dest}")
else:
    print(f"Imagen de perfil ya existía: {default_profile_dest}")

if not os.path.exists(default_cover_dest):
    shutil.copy(os.path.join(recursos, "default.jpg"), default_cover_dest)
    print(f"Imagen de portada por defecto copiada: {default_cover_dest}")
else:
    print(f"Imagen de portada ya existía: {default_cover_dest}")

print("\n✅ Estructura completa lista, con carpetas, archivos y uploads por defecto seguros.")
