# TallerTech

> **English:** Management system for auto repair shops: customers, vehicles, appointments, inspections, diagnostics and invoicing. FastAPI + SQLAlchemy REST API with JWT login, and a React + Vite frontend. University project.

Sistema de gestión para talleres de automóviles en Colombia: clientes, vehículos, citas, inspecciones, diagnósticos y facturación. Proyecto universitario.

## Tecnologías

- **Backend:** FastAPI, SQLAlchemy, Pydantic, JWT (python-jose) y contraseñas cifradas con bcrypt (passlib)
- **Base de datos:** SQLite
- **Frontend:** React 19, Vite, React Router, Axios y jsPDF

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
│   ├── .env.example
│   └── requirements.txt
└── frontend/
    └── gestion-clientes-frontend/   # Aplicación React
```

## Cómo ejecutarlo

Necesitas Python 3.11 o superior y Node.js. Los comandos son para PowerShell, desde la raíz del repositorio.

### Backend

```powershell
cd backend
python -m venv venv
venv\Scriptsctivate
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
