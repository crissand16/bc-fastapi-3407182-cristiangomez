# 🏡 Casa Hogar API - Adultos Mayores

API desarrollada con FastAPI para la gestión de residentes, cuidadores y actividades en una casa hogar.

Proyecto correspondiente a la Semana 01 del Bootcamp FastAPI.

---

# 📌 Descripción

Esta API simula la administración de una casa hogar para adultos mayores, permitiendo gestionar información básica de residentes, cuidadores y servicios según horario.

---

# 🚀 Tecnologías utilizadas

- Python 3.10+
- FastAPI
- Type Hints
- Path Parameters
- Query Parameters
- Uvicorn

---

# ⚙️ Instalación y ejecución

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

# 🌐 Documentación

Una vez ejecutado el servidor, puedes acceder a:

Swagger UI: http://127.0.0.1:8000/docs
ReDoc: http://127.0.0.1:8000/redoc

# 📡 Endpoints
🏠 GET /

Devuelve información general de la API.

👨‍⚕️ GET /caregiver/{name}

Mensaje de bienvenida para cuidadores.

Parámetros:

name (path): nombre del cuidador
language (query): idioma (es, en, fr)
👵 GET /residents/{resident_id}/info

Información de un residente.

Parámetros:

resident_id (path): ID del residente
detail_level (query): basic | full
⏰ GET /service/schedule

Devuelve servicios según la hora del día.

Query:

hour: número entre 0 y 23
❤️ GET /health

Verifica el estado de la API.

# 🧠 Funcionamiento

La API simula un sistema de casa hogar con:

Turnos:
🌅 Mañana (6-11)
🌇 Tarde (12-17)
🌙 Noche (18-23)
Mensajes personalizados para cuidadores según idioma
Información básica y detallada de residentes
Servicios dinámicos según la hora del día

# 📦 Ejemplo de respuesta

```json
{"message": "Bienvenido al sistema de la casa hogar, Juan",
  "caregiver": "Juan",
  "language": "es"
}
```

# 📌 Estado del proyecto

✔ API funcional
✔ Endpoints básicos implementados
✔ Documentación automática con Swagger
✔ Proyecto educativo Bootcamp FastAPI