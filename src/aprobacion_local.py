"""Aprobacion humana y escritura controlada."""

from datetime import datetime
from pathlib import Path
from uuid import uuid4

from langgraph.types import interrupt


SALIDAS = Path(__file__).resolve().parent.parent / "salidas"


def solicitar_aprobacion(estado):

    if estado.get("valido") is not True:
        return {"aprobado": False}

    decision = interrupt({
        "accion": "guardar_reporte",
        "nivel": 3,
        "borrador": estado["borrador"]
    })

    aprobado = decision == "aprobar"

    print(
        "[HITL] APROBADO" if aprobado
        else "[HITL] RECHAZADO",
        flush=True
    )

    return {"aprobado": aprobado}


def guardar_reporte(estado):

    if (
        estado.get("valido") is not True
        or estado.get("aprobado") is not True
    ):
        raise PermissionError(
            "Escritura sin autorizacion"
        )

    nombre = (
        f"SIGIA_{datetime.now():%Y%m%d_%H%M%S}_"
        f"{uuid4().hex[:8]}.md"
    )

    archivo = SALIDAS / nombre

    contenido = (
        "# SIGIA Local U5\n\n"
        "Estado: aprobado por el usuario\n\n"
        "Datos sinteticos para fines academicos.\n\n"
        "## Borrador de atencion\n\n"
        + estado["borrador"]
        + "\n"
    )

    with archivo.open("x", encoding="utf-8") as f:
        f.write(contenido)

    print("[GUARDAR] Reporte creado:", nombre)

    return {"archivo": nombre}
