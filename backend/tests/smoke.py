"""Recorre el flujo principal contra una API encendida. Solo usa la librería estándar.

Uso: python backend/tests/smoke.py [http://localhost:8000]
"""
import json
import sys
import urllib.request
import uuid

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000"
token = None


def llamar(metodo, ruta, cuerpo=None):
    req = urllib.request.Request(BASE + ruta, method=metodo)
    req.add_header("Content-Type", "application/json")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    datos = json.dumps(cuerpo).encode() if cuerpo is not None else None
    with urllib.request.urlopen(req, datos, timeout=15) as res:
        print(f"ok  {metodo} {ruta}")
        return json.load(res)


n = uuid.uuid4().hex[:8]
cliente, placa, diag, factura = f"C{n}", f"P{n}", f"D{n}", f"F{n}"
usuario = {"id_usuario": f"prueba-{n}", "contraseña": uuid.uuid4().hex}

llamar("POST", "/usuarios", usuario)
token = llamar("POST", "/login", usuario)["access_token"]
llamar("POST", "/clientes/", {"id": cliente, "nombre": "Cliente de prueba", "tecnomecanica": "2027-01-31"})
llamar("POST", "/vehiculos", {"placa": placa, "marca": "Renault", "modelo": "Logan", "cliente_id": cliente})
llamar("POST", "/citas", {
    "id_cita": f"A{n}", "id_cliente": cliente, "placa": placa,
    "fecha": "2027-01-15", "hora": "09:30", "id_servicio": "srv001",
})
llamar("POST", "/diagnosticos/completo", {
    "id_diagnostico": diag, "placa": placa, "fecha": "2027-01-15",
    "detalles": [
        {"id_detalle": f"{n}-1", "id_diagnostico": diag, "componente": "frenos", "valor": 1},
        {"id_detalle": f"{n}-2", "id_diagnostico": diag, "componente": "bateria", "valor": "Falla"},
    ],
})
llamar("POST", "/facturas", {
    "id_factura": factura, "id_cliente": cliente, "placa": placa,
    "fecha": "2027-01-15", "subtotal": 100, "impuestos": 16, "total": 116,
})
llamar("POST", "/detalle-factura", {
    "id_detalle": f"{n}-f", "id_factura": factura, "id_servicio": "manual", "precio": 100,
})
llamar("POST", "/consumos", {
    "id_consumo": f"{n}-c", "cliente_id": cliente, "vehiculo_id": placa,
    "servicio": "Cambio de Aceite", "costo": 30, "fecha": "2027-01-15",
})
llamar("POST", "/inspecciones", {"id_inspeccion": f"I{n}", "placa": placa, "fecha": "2027-01-15"})
llamar("POST", "/detalle-inspeccion", {
    "id_detalle": f"{n}-i", "id_inspeccion": f"I{n}", "parte": "Luces", "estado": "Bueno",
})

assert any(c["id_consumo"] == f"{n}-c" for c in llamar("GET", "/consumos"))
assert llamar("GET", f"/consumos/placa/{placa}")[0]["servicio"] == "Cambio de Aceite"
assert llamar("GET", f"/facturas/placa/{placa}")[0]["id_factura"] == factura
assert llamar("GET", f"/inspecciones/placa/{placa}")[0]["parte"] == "Luces"
assert any(c["id"] == cliente for c in llamar("GET", "/clientes"))
assert len(llamar("GET", f"/detalle-diagnostico-por-placa?placa={placa}")) == 2
assert llamar("GET", f"/facturas/{factura}")["total"] == 116
print("Todo en orden")
