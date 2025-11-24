from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

from database import (
    init_db,
    get_all_reservas,
    insert_reserva,
    get_reserva_by_id,
    update_reserva,
    delete_reserva,
)

app = FastAPI()

# CORS para el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Reserva(BaseModel):
    id: Optional[int] = None
    cliente: str
    servicio: str
    fecha: str
    hora: str
    duracion: str
    estado: str


# Inicializar base de datos
init_db()


@app.get("/reservas", response_model=List[Reserva])
def listar_reservas():
    filas = get_all_reservas()
    return [Reserva(**fila) for fila in filas]


@app.post("/reservas", response_model=Reserva)
def crear_reserva(reserva: Reserva):
    nuevo_id = insert_reserva(
        reserva.cliente,
        reserva.servicio,
        reserva.fecha,
        reserva.hora,
        reserva.duracion,
        reserva.estado,
    )
    reserva.id = nuevo_id
    return reserva


@app.get("/reservas/{reserva_id}", response_model=Reserva)
def obtener_reserva(reserva_id: int):
    fila = get_reserva_by_id(reserva_id)
    if not fila:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")
    return Reserva(**fila)


@app.put("/reservas/{reserva_id}", response_model=Reserva)
def actualizar_reserva(reserva_id: int, datos: Reserva):
    existente = get_reserva_by_id(reserva_id)
    if not existente:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")

    ok = update_reserva(
        reserva_id,
        datos.cliente,
        datos.servicio,
        datos.fecha,
        datos.hora,
        datos.duracion,
        datos.estado,
    )
    if not ok:
        raise HTTPException(status_code=400, detail="No se pudo actualizar la reserva")

    datos.id = reserva_id
    return datos


@app.delete("/reservas/{reserva_id}")
def eliminar_reserva(reserva_id: int):
    existente = get_reserva_by_id(reserva_id)
    if not existente:
        raise HTTPException(status_code=404, detail="Reserva no encontrada")

    ok = delete_reserva(reserva_id)
    if not ok:
        raise HTTPException(status_code=400, detail="No se pudo eliminar la reserva")

    return {"mensaje": "Reserva eliminada correctamente"}

