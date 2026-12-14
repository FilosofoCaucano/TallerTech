# TallerTech

> **English:** Management system for auto repair shops: customers, vehicles, appointments, inspections, diagnostics and invoicing. FastAPI + SQLAlchemy REST API with JWT login, and a React + Vite frontend. Runs on PostgreSQL with Docker Compose, or on SQLite without Docker. University project.

Sistema de gestión para talleres de automóviles en Colombia: clientes, vehículos, citas, inspecciones, diagnósticos y facturación. Proyecto universitario.

## Tecnologías

- **Backend:** FastAPI, SQLAlchemy, Pydantic, JWT (python-jose) y contraseñas cifradas con bcrypt (passlib)
- **Base de datos:** PostgreSQL con Docker, o SQLite para desarrollo rápido
- **Frontend:** React 19, Vite, React Router, Axios y jsPDF
- **Contenedores:** Docker Compose (base de datos, API y frontend con nginx)

## Estructura

```text
TallerTech/
├── backend/
│   ├── app/
│   │   ├── main.py      # Arranque de la API
│   │   ├── models/      # Tablas (SQLAlchemy) y conexión a la base de datos
│   │   ├── routes/      # Endpoints
│   │   ├── schemas/     # Validación (Pydantic)
│   │   └── utils/       # Seguridad y JWT
│   ├── tests/           # Prueba del flujo principal
│   ├── Dockerfile
│   ├── .env.example
│   └── requirements.txt
├── docker-compose.yml
└── frontend/
    └── gestion-clientes-frontend/   # Aplicación React
```

## Cómo ejecutarlo con Docker

Levanta PostgreSQL, la API y el frontend juntos. Solo necesitas Docker.

1. Copia `.env.example` a `.env` y completa `SECRET_KEY` y `POSTGRES_PASSWORD`.
2. Arranca todo:

```powershell
docker compose up --build
```

La aplicación abre en <http://localhost:5173> y la documentación de la API en <http://localhost:8000/docs>. Los datos quedan en el volumen `datos_postgres`.

Para probar el flujo principal (cliente, vehículo, cita, diagnóstico y factura) con todo encendido:

```powershell
python backend/tests/smoke.py
```

GitHub Actions hace esta misma prueba sobre PostgreSQL en cada cambio.

## Cómo ejecutarlo sin Docker

Usa SQLite. Necesitas Python 3.11 o superior y Node.js. Los comandos son para PowerShell, desde la raíz del repositorio.

### Backend

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```

Pega la clave generada en `SECRET_KEY`, dentro de `backend/.env`, y arranca la API:

```powershell
python -m uvicorn app.main:app --reload
```

Las tablas se crean solas en el primer arranque. La documentación interactiva queda en <http://localhost:8000/docs>.

### Frontend

En otra terminal:

```powershell
cd frontend/gestion-clientes-frontend
npm install
npm run dev
```

La aplicación abre en <http://localhost:5173>.

## Autenticación

1. Crea un usuario con `POST /usuarios`.
2. Inicia sesión con `POST /login`.

Ambos reciben el mismo cuerpo:

```json
{ "id_usuario": "tu_usuario", "contraseña": "tu_contraseña" }
```

El login devuelve un token que se envía en la cabecera `Authorization: Bearer <token>`.

## Autores

Desarrollado por Willi y Ricardo.
