# TallerTech

Management system for auto repair shops in Colombia: customers, vehicles, appointments, inspections, diagnostics and invoicing. A FastAPI REST API with JWT login and a React frontend, running on PostgreSQL with Docker Compose. University project.

> **En español:** sistema de gestión para talleres de automóviles: clientes, vehículos, citas, inspecciones, diagnósticos y facturación. API en FastAPI con login JWT y frontend en React, sobre PostgreSQL con Docker Compose. Proyecto universitario. Los pasos de abajo sirven igual: los comandos no cambian.

## Architecture

```mermaid
flowchart LR
    user([Browser]) -->|"localhost:5173"| front["Frontend<br/>React + Vite<br/>served by nginx"]
    user -->|"REST + JWT<br/>localhost:8000"| api["Backend<br/>FastAPI + SQLAlchemy<br/>Pydantic schemas"]
    api -->|SQL| db[("PostgreSQL 17<br/>volume: datos_postgres")]
    ci["GitHub Actions"] -.->|"docker compose up<br/>+ smoke test"| api
```

- **Frontend:** the React app is built with Vite and served as static files by nginx. The browser loads it and then calls the API directly.
- **Backend:** FastAPI routes (`routes/`) validate input with Pydantic (`schemas/`) and read and write through SQLAlchemy models (`models/`). Customer, consumption, inspection and invoice routes require a JWT from the login endpoint.
- **Database:** PostgreSQL in Docker, with data kept in a named volume. Without Docker, the same models run on SQLite.
- **CI:** on every push and pull request, GitHub Actions starts the three containers and runs the main flow (customer, vehicle, appointment, diagnosis and invoice) against PostgreSQL.

## Tech stack

- **Backend:** FastAPI, SQLAlchemy, Pydantic, JWT (python-jose) and bcrypt password hashing (passlib)
- **Database:** PostgreSQL with Docker, or SQLite for quick local development
- **Frontend:** React 19, Vite, React Router, Axios, Chart.js and jsPDF
- **Containers:** Docker Compose (database, API, and frontend on nginx)

## Project structure

```text
TallerTech/
├── backend/
│   ├── app/
│   │   ├── main.py      # API entry point
│   │   ├── models/      # Tables (SQLAlchemy) and database connection
│   │   ├── routes/      # Endpoints
│   │   ├── schemas/     # Validation (Pydantic)
│   │   └── utils/       # Security and JWT
│   ├── tests/           # Main-flow test
│   ├── Dockerfile
│   ├── .env.example
│   └── requirements.txt
├── docker-compose.yml
└── frontend/
    └── gestion-clientes-frontend/   # React app
```

## Run it with Docker

Starts PostgreSQL, the API and the frontend together. You only need Docker.

1. Copy `.env.example` to `.env` and fill in `SECRET_KEY` and `POSTGRES_PASSWORD`.
2. Start everything:

```powershell
docker compose up --build
```

The app opens at <http://localhost:5173> and the API docs at <http://localhost:8000/docs>. Data is stored in the `datos_postgres` volume.

To test the main flow (customer, vehicle, appointment, diagnosis and invoice) while everything is running:

```powershell
python backend/tests/smoke.py
```

GitHub Actions runs this same test on PostgreSQL for every change.

## Run it without Docker

Uses SQLite. You need Python 3.11 or later and Node.js. Commands are for PowerShell, from the repository root.

### Backend

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```

Paste the generated key into `SECRET_KEY` in `backend/.env`, then start the API:

```powershell
python -m uvicorn app.main:app --reload
```

Tables are created on first start. Interactive docs are at <http://localhost:8000/docs>.

### Frontend

In another terminal:

```powershell
cd frontend/gestion-clientes-frontend
npm install
npm run dev
```

The app opens at <http://localhost:5173>.

## Authentication

1. Create a user with `POST /usuarios`.
2. Log in with `POST /login`.

Both take the same body (field names are in Spanish, as in the API):

```json
{ "id_usuario": "your_username", "contraseña": "your_password" }
```

Login returns a token, sent in the `Authorization: Bearer <token>` header.

## Authors

Built by Willi and Ricardo.
