from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
import os

from dotenv import load_dotenv

load_dotenv()

# Encriptado de contraseñas
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Clave secreta y config del token
SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError(
        "Falta la variable SECRET_KEY. Copia backend/.env.example a backend/.env "
        "y pon ahí una clave propia."
    )
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def encriptar(pwd: str) -> str:
    return pwd_context.hash(pwd)

def verificar(pwd: str, hashed: str) -> bool:
    return pwd_context.verify(pwd, hashed)

def crear_token(data: dict, tiempo: int = ACCESS_TOKEN_EXPIRE_MINUTES):
    """
    data debe traer al menos {"sub": <id_usuario>}
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=tiempo)
    to_encode.update({"exp": expire})           # ✅ NO vuelvas a tocar "sub"
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


