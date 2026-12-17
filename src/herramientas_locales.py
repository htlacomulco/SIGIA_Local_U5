"""Herramientas locales de SIGIA U5."""

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO = RAIZ / "datos" / "tickets.json"

IMPACTO = {"bajo": 1, "medio": 2, "alto": 3}
URGENCIA = {"baja": 1, "media": 2, "alta": 3}


def cargar_tickets():
    tickets = json.loads(
        ARCHIVO.read_text(encoding="utf-8")
    )

    if not isinstance(tickets, list):
        raise ValueError("Formato de tickets invalido")

    vistos = set()

    for ticket in tickets:
        identificador = ticket["ticket_id"]

        if not re.fullmatch(r"T-\d{3}", identificador):
            raise ValueError("ID invalido")

        if identificador in vistos:
            raise ValueError("ID duplicado")

        vistos.add(identificador)

        if ticket["estado"] not in (
            "ABIERTO", "CERRADO"
        ):
            raise ValueError("Estado invalido")

        if ticket["impacto"] not in IMPACTO:
            raise ValueError("Impacto invalido")

        if ticket["urgencia"] not in URGENCIA:
            raise ValueError("Urgencia invalida")

    return tickets


def listar_tickets_abiertos():
    return [
        t for t in cargar_tickets()
        if t["estado"] == "ABIERTO"
    ]


def leer_ticket(ticket_id):

    if not isinstance(ticket_id, str):
        return {"error": "ID invalido"}

    if not re.fullmatch(r"T-\d{3}", ticket_id):
        return {"error": "Formato de ID invalido"}

    for ticket in cargar_tickets():
        if ticket["ticket_id"] == ticket_id:
            return ticket

    return {"error": "Ticket no encontrado"}


def estimar_prioridad(ticket_id):

    ticket = leer_ticket(ticket_id)

    if "error" in ticket:
        return ticket

    if ticket["estado"] != "ABIERTO":
        return {"error": "El ticket no esta abierto"}

    puntos = (
        IMPACTO[ticket["impacto"]]
        + URGENCIA[ticket["urgencia"]]
    )

    if puntos == 6:
        prioridad = "P1"
    elif puntos >= 4:
        prioridad = "P2"
    else:
        prioridad = "P3"

    return {
        "ticket_id": ticket_id,
        "puntuacion": puntos,
        "prioridad": prioridad
    }


def priorizar_tickets_abiertos():

    resultados = []

    for ticket in listar_tickets_abiertos():
        prioridad = estimar_prioridad(
            ticket["ticket_id"]
        )

        resultados.append({
            **ticket,
            **prioridad
        })

    return sorted(
        resultados,
        key=lambda t: (
            -t["puntuacion"],
            t["ticket_id"]
        )
    )
