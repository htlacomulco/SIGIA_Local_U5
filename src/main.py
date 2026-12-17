"""Arranque de SIGIA Local U5."""

import json
import os

from motor_local import MotorLocal
from grafo_local import construir_grafo


def main():

    print("=== SIGIA LOCAL U5 ===")

    ruta = os.getenv(
        "MODELO_DIR",
        "/modelos/qwen3-0.6b-int8"
    )

    motor = MotorLocal(ruta, "CPU")

    agente = construir_grafo(motor)

    resultado = agente.invoke(
        {
            "solicitud": (
                "Genera un borrador de atencion "
                "para todos los tickets abiertos, "
                "respetando el orden de prioridad."
            )
        },
        config={"recursion_limit": 10}
    )

    print("\n=== BORRADOR GENERADO ===")
    print(resultado["borrador"])

    print("\n=== METRICAS DEL MODELO ===")
    print(json.dumps(
        resultado["metricas"],
        indent=2,
        ensure_ascii=False
    ))

    print("\n=== VALIDACION ===")
    print(resultado["validacion"])

    print("\nEstado: BORRADOR SIN APROBACION HUMANA")

    if not resultado["valido"]:
        print("PRUEBA NO SUPERADA")
        return 1

    print("GRAFO LOCAL VALIDADO")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
