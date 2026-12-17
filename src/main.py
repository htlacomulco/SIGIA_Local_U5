"""Arranque operativo de SIGIA Local U5."""

import json
import os
import hashlib
from pathlib import Path
from auditoria_local import Auditoria
from uuid import uuid4

from langgraph.types import Command

from guardrail_localidad import exigir_red_aislada


def main():

    auditoria = Auditoria()

    auditoria.registrar(
        "inicio",
        tarea="priorizar_tickets",
        dispositivo="CPU",
        modelo="qwen3-0.6b-int8"
    )

    print("=== SIGIA LOCAL U5 ===")

    ruta = os.getenv(
        "MODELO_DIR",
        "/modelos/qwen3-0.6b-int8"
    )

    print("\n=== POLITICA DE LOCALIDAD ===")

    try:
        localidad = exigir_red_aislada()

    except Exception as error:

        auditoria.registrar(
            "localidad_bloqueada",
            motivo=type(error).__name__
        )

        auditoria.registrar(
            "fin",
            aprobado=False,
            motivo="localidad_no_autorizada"
        )

        print("EJECUCION BLOQUEADA POR LOCALIDAD")
        print(error)
        print("MODELO NO CARGADO")

        return 2

    auditoria.registrar(
        "localidad",
        **localidad
    )

    print("POLITICA DE LOCALIDAD VALIDADA")
    print(
        "Interfaces activas:",
        localidad["interfaces_activas"]
    )

    from habilidades_locales import cargar_habilidades
    from habilidades_locales import prompt_de_redaccion

    try:
        habilidades = cargar_habilidades()
        prompt_de_redaccion(habilidades)

    except Exception as error:

        auditoria.registrar(
            "habilidades_bloqueadas",
            motivo=type(error).__name__
        )

        auditoria.registrar(
            "fin",
            aprobado=False,
            motivo="habilidades_invalidas"
        )

        print("EJECUCION BLOQUEADA POR HABILIDADES INVALIDAS")
        print(error)
        print("MODELO NO CARGADO")

        return 3

    auditoria.registrar(
        "habilidades_validadas",
        nombres=sorted(habilidades)
    )

    print("HABILIDADES LOCALES VALIDADAS")

    from motor_local import MotorLocal
    from grafo_local import construir_grafo

    from integridad_modelo import verificar_modelo

    try:
        integridad = verificar_modelo(ruta)

    except Exception as error:

        auditoria.registrar(
            "modelo_bloqueado",
            motivo=type(error).__name__
        )

        auditoria.registrar(
            "fin",
            aprobado=False,
            motivo="modelo_no_autorizado"
        )

        print("MODELO BLOQUEADO POR INTEGRIDAD")
        print(error)
        print("INFERENCIA NO INICIADA")

        return 4

    auditoria.registrar(
        "modelo_integro",
        **integridad
    )

    print("INTEGRIDAD DEL MODELO VALIDADA")

    motor = MotorLocal(ruta, "CPU")

    agente = construir_grafo(
        motor,
        con_aprobacion=True,
        auditoria=auditoria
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
        auditoria.registrar(
            "escritura_bloqueada",
            motivo="borrador_invalido"
        )

        print("BORRADOR INVALIDO. NO GUARDADO.")
        return 1

    if not resultado.get("__interrupt__"):
        print("ERROR: NO SE ACTIVO LA APROBACION")
        return 1

    print("\n=== INTERVENCION HUMANA ===")
    print("Accion pendiente: guardar reporte")
    print("Nivel de riesgo: 3")
    print("Estado: ESPERANDO APROBACION")

    auditoria.registrar(
        "pausa_hitl",
        accion="guardar_reporte",
        nivel=3
    )

    try:
        decision = input(
            "Escribe aprobar o rechazar: "
        ).strip().lower()
    except (EOFError, KeyboardInterrupt):
        decision = "rechazar"

    if decision != "aprobar":
        decision = "rechazar"

    auditoria.registrar(
        "decision_humana",
        decision=decision,
        accion="guardar_reporte"
    )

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

        archivo = (
            Path(__file__).resolve().parent.parent
            / "salidas" / resultado["archivo"]
        )

        auditoria.registrar(
            "reporte_guardado",
            archivo=archivo.name,
            sha256=hashlib.sha256(
                archivo.read_bytes()
            ).hexdigest()
        )
    else:
        auditoria.registrar(
            "escritura_bloqueada",
            motivo="rechazado_por_usuario"
        )

        print("\nREPORTE RECHAZADO. NO GUARDADO.")

    auditoria.registrar(
        "fin",
        aprobado=resultado.get("aprobado", False)
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
