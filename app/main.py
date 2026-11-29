from fastapi import FastAPI, HTTPException

app = FastAPI(title="Café Campus API", version="1.0.0")

# Datos en memoria: suficiente para la demo, sin base de datos.
BEBIDAS = [
    {"id": 1, "nombre": "Tinto Campesino", "categoria": "caliente", "precio": 2500},
    {"id": 2, "nombre": "Lulada Udenar", "categoria": "fria", "precio": 4500},
    {"id": 3, "nombre": "Café Latte", "categoria": "caliente", "precio": 5500},
    {"id": 4, "nombre": "Bebida Error", "categoria": "fria", "precio": -1000},
]


@app.get("/")
def inicio():
    return {
        "servicio": "Café Campus API",
        "mensaje": "API lista para la demo de GitHub Actions",
    }


@app.get("/salud")
def salud():
    # Endpoint simple para verificar que el servicio responde.
    return {"status": "ok"}


@app.get("/bebidas")
def listar_bebidas():
    return BEBIDAS


@app.get("/bebidas/{bebida_id}")
def obtener_bebida(bebida_id: int):
    for bebida in BEBIDAS:
        if bebida["id"] == bebida_id:
            return bebida
    raise HTTPException(status_code=404, detail="Bebida no encontrada")
