from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import SessionLocal
from app.models.consumo import Consumo
from app.models.cliente import Cliente
from app.models.vehiculo import Vehiculo
from app.schemas.consumo_schema import ConsumoCrear, ConsumoOut
from app.utils.auth_dependency import obtener_usuario_actual

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/consumos", response_model=list[ConsumoOut], dependencies=[Depends(obtener_usuario_actual)])
def listar_consumos(db: Session = Depends(get_db)):
    return db.query(Consumo).order_by(Consumo.fecha).all()


@router.get("/consumos/placa/{placa}", response_model=list[ConsumoOut], dependencies=[Depends(obtener_usuario_actual)])
def listar_consumos_por_placa(placa: str, db: Session = Depends(get_db)):
    return db.query(Consumo).filter(Consumo.vehiculo_id == placa).order_by(Consumo.fecha).all()


@router.post("/consumos", response_model=ConsumoOut, dependencies=[Depends(obtener_usuario_actual)])
def crear_consumo(consumo: ConsumoCrear, db: Session = Depends(get_db)):
    if db.query(Consumo).filter(Consumo.id_consumo == consumo.id_consumo).first():
        raise HTTPException(status_code=400, detail="El consumo ya existe")
    vehiculo = db.query(Vehiculo).filter(Vehiculo.placa == consumo.vehiculo_id).first()
    if not vehiculo or vehiculo.cliente_id != consumo.cliente_id:
        raise HTTPException(status_code=400, detail="El vehículo no pertenece a ese cliente")
    nuevo = Consumo(**consumo.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo


@router.get("/consumos/datos-prueba")
def insertar_datos_prueba(db: Session = Depends(get_db)):
    consumos = [
        Consumo(id_consumo="1", cliente_id="001", vehiculo_id="ABC123", servicio="Cambio Aceite", costo=30.0, fecha="2024-05-01"),
        Consumo(id_consumo="2", cliente_id="002", vehiculo_id="XYZ789", servicio="Alineación", costo=50.0, fecha="2024-05-02"),
        Consumo(id_consumo="3", cliente_id="003", vehiculo_id="LMN456", servicio="Cambio Aceite", costo=30.0, fecha="2024-05-03"),
    ]
    db.add_all(consumos)
    db.commit()
    return {"message": "Datos insertados"}

