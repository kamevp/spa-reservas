import sqlite3
from typing import List, Dict, Any

DB_NAME = "spa_reservas.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # para obtener diccionarios
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS reservas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente TEXT NOT NULL,
            servicio TEXT NOT NULL,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL,
            duracion TEXT NOT NULL,
            estado TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def get_all_reservas() -> List[Dict[str, Any]]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, cliente, servicio, fecha, hora, duracion, estado "
        "FROM reservas ORDER BY fecha, hora"
    )
    rows = cur.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def insert_reserva(cliente: str, servicio: str, fecha: str, hora: str, duracion: str, estado: str) -> int:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO reservas (cliente, servicio, fecha, hora, duracion, estado) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (cliente, servicio, fecha, hora, duracion, estado),
    )
    conn.commit()
    reserva_id = cur.lastrowid
    conn.close()
    return reserva_id


def get_reserva_by_id(reserva_id: int) -> Dict[str, Any] | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, cliente, servicio, fecha, hora, duracion, estado "
        "FROM reservas WHERE id = ?",
        (reserva_id,),
    )
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def update_reserva(
    reserva_id: int,
    cliente: str,
    servicio: str,
    fecha: str,
    hora: str,
    duracion: str,
    estado: str,
) -> bool:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        UPDATE reservas
        SET cliente = ?, servicio = ?, fecha = ?, hora = ?, duracion = ?, estado = ?
        WHERE id = ?
        """,
        (cliente, servicio, fecha, hora, duracion, estado, reserva_id),
    )
    conn.commit()
    actualizado = cur.rowcount > 0
    conn.close()
    return actualizado


def delete_reserva(reserva_id: int) -> bool:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM reservas WHERE id = ?", (reserva_id,))
    conn.commit()
    eliminado = cur.rowcount > 0
    conn.close()
    return eliminado
