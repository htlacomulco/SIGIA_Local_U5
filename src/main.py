"""Arranque operativo de SIGIA Local U5."""

import json
import os
from uuid import uuid4

from langgraph.types import Command

from motor_local import MotorLocal
from grafo_local import construir_grafo


def main():

    print("=== SIGIA LOCAL U5 ===")

    ruta = os.getenv(
        "MODELO_DIR",
        "/modelos/qwen3-0.6b-int8"
    )

    motor = MotorLocal(ruta, "CPU")

    agente = construir_grafo(
        motor,
        con_aprobacion=True
    )

    config = {
        "configurable": {
            "thread_id": uuid4().hex
        },
        "recursion_limit": 12
    }

    resultado = agente.invoke(
        {
            "solicitud": (
                "Genera un borrador de atencion "
                "para todos los tickets abiertos, "
                "respetando el orden de prioridad."
            )
        },
        config=config
    )

    print("\n=== BORRADOR GENERADO ===")
    print(resultado["borrador"])

    print("\n=== METRICAS ===")
    print(json.dumps(
        resultado["metricas"],
        indent=2,
        ensure_ascii=False
    ))

    print("\n=== VALIDACION ===")
    print(resultado["validacion"])

    if not resultado.get("valido"):
        print("BORRADOR INVALIDO. NO GUARDADO.")
        return 1

    if not resultado.get("__interrupt__"):
        print("ERROR: NO SE ACTIVO LA APROBACION")
        return 1

    print("\n=== INTERVENCION HUMANA ===")
    print("Accion pendiente: guardar reporte")
    print("Nivel de riesgo: 3")
    print("Estado: ESPERANDO APROBACION")

    try:
        decision = input(
            "Escribe aprobar o rechazar: "
        ).strip().lower()
    except (EOFError, KeyboardInterrupt):
        decision = "rechazar"

    if decision != "aprobar":
        decision = "rechazar"

    resultado = agente.invoke(
        Command(resume=decision),
        config=config
    )

    if resultado.get("aprobado") is True:
        if not resultado.get("archivo"):
            print("ERROR: REPORTE NO GENERADO")
            return 1

        print("\nREPORTE APROBADO Y GUARDADO")
        print("Archivo:", resultado["archivo"])
    else:
        print("\nREPORTE RECHAZADO. NO GUARDADO.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
