# 📹 Flask Video App — Proyecto Portfolio Backend

Aplicación web desarrollada con **Flask** orientada a demostrar competencias de **backend junior / práctica profesional**, incluyendo autenticación segura, control de acceso, logging profesional y manejo de base de datos.

---

## 🚀 Características principales

### 🔐 Autenticación y Seguridad
- Login con **contraseñas hasheadas** (`bcrypt`)
- **Bloqueo automático** tras 3 intentos fallidos
- Registro de **último inicio de sesión**
- Gestión de sesión con Flask
- Logout seguro

### 👤 Gestión de Usuarios
- Usuario administrador por defecto
- Soporte para imágenes de perfil y portada
- Persistencia en base de datos SQLite

### 📊 Logging profesional
- Logs personalizados (no solo Werkzeug)
- Registro de:
  - Arranque del servidor
  - Requests HTTP
  - Login exitoso / fallido
  - Logout
  - Bloqueos de usuario
- Logs en **archivo + consola**
- **Logs rotativos** (`RotatingFileHandler`)

### 📁 Manejo de Archivos
- Subida de videos
- Control de extensiones permitidas
- Límite de tamaño configurado

### 🧱 Arquitectura limpia
- Uso de **Blueprints**
- Separación clara de responsabilidades
- Configuración centralizada
- Preparado para escalar

---

## 🗂️ Estructura del proyecto

```text
app_video/
│
├── app.py
├── config.py
├── create_db.py
├── database.db
├── logs/
│ └── app.log
├── routes/
│ ├── auth_routes.py
│ ├── main_routes.py
│ ├── profile.py
│ └── video_routes.py
├── templates/
│ ├── login.html
│ ├── dashboard.html
│ └── errors/
│ ├── 404.html
│ └── 405.html
├── static/
│ └── uploads/
│ ├── profiles/
│ ├── covers/
│ └── videos/
└── README.md


---

## 🛠️ Tecnologías utilizadas

- **Python 3**
- **Flask**
- **SQLite**
- **bcrypt**
- **Werkzeug**
- **Logging estándar de Python**

---

## ⚙️ Instalación y ejecución

### 1️⃣ Crear entorno virtual
```bash
python -m venv venv

2️⃣ Activar entorno virtual
Windows:
venv\Scripts\activate
Linux / Mac:
source venv/bin/activate

3️⃣ Instalar dependencias
pip install flask bcrypt

4️⃣ Crear base de datos
python create_db.py

5️⃣ Ejecutar la aplicación
python app.py

🔑 Usuario administrador por defecto
Usuario	Contraseña
admin	1234

⚠️ Solo para desarrollo / demostración.

🧪 Seguridad implementada

Hash de contraseñas (bcrypt)

Bloqueo tras intentos fallidos

Registro de eventos críticos

Protección contra fuerza bruta básica

Manejo seguro de sesiones

📈 Estado del proyecto

✔ Funcional
✔ Seguro (nivel junior)
✔ Listo para portfolio
✔ Escalable

🎯 Objetivo del proyecto

Este proyecto fue desarrollado como portfolio personal para:

Postulación a práctica profesional

Postulación a desarrollador backend junior

Demostración de buenas prácticas en Flask

📌 Posibles mejoras futuras

Roles (admin / user)

Tests automáticos con pytest

Migración a PostgreSQL

API REST

Autenticación JWT

Panel de administración

👨‍💻 Autor

Felipe Espinoza
Proyecto desarrollado con fines educativos y profesionales.