from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

from dotenv import load_dotenv

load_dotenv()

# SQLite por defecto. Con Docker se usa PostgreSQL (ver docker-compose.yml)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

# check_same_thread solo existe en SQLite; PostgreSQL rechaza esa opción
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
