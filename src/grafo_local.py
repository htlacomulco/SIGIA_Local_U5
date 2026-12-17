"""Grafo de ejecucion local de SIGIA U5."""

import json
import re
from typing import TypedDict

from langgraph.graph import StateGraph, START, END

import herramientas_locales as herramientas

from langgraph.checkpoint.memory import MemorySaver
from aprobacion_local import solicitar_aprobacion, guardar_reporte


class EstadoSIGIA(TypedDict, total=False):

    solicitud: str
    tickets: list[dict]
    borrador: str
    metricas: dict
    valido: bool
    validacion: str
    aprobado: bool
    archivo: str


def construir_grafo(motor, con_aprobacion=False, auditoria=None):

    def registrar(evento, **datos):
        if auditoria is not None:
            auditoria.registrar(evento, **datos)

    def consultar(estado):

        tickets = herramientas.priorizar_tickets_abiertos()

        print(
            f"[NODO 1] CONSULTAR: {len(tickets)} tickets",
            flush=True
        )

        registrar(
            "herramienta",
            herramienta="priorizar_tickets_abiertos",
            resultado="ok",
            cantidad=len(tickets)
        )

        return {"tickets": tickets}

    def redactar(estado):

        print(
            "[NODO 2] REDACTAR: modelo local OpenVINO",
            flush=True
        )

        datos = json.dumps(
            estado["tickets"],
            ensure_ascii=False
        )

        mensajes = [
            {
                "role": "system",
                "content": (
                    "Eres SIGIA, asistente de soporte tecnico. "
                    "Usa solo los tickets proporcionados. "
                    "No cambies sus IDs ni prioridades. "
                    "Escribe una recomendacion breve por ticket. "
                    "Usa el formato ID | PRIORIDAD | RECOMENDACION. "
                    "Una linea por ticket, sin encabezados."
                )
            },
            {
                "role": "user",
                "content": (
                    estado["solicitud"]
                    + "\nTickets verificados:\n"
                    + datos
                )
            }
        ]

        resultado = motor.generar(
            mensajes,
            max_tokens=180
        )

        texto = resultado["respuesta"]

        metricas = {
            k: v
            for k, v in resultado.items()
            if k != "respuesta"
        }

        registrar("inferencia", **metricas)

        return {
            "borrador": texto,
            "metricas": metricas
        }

    def verificar(estado):

        print(
            "[NODO 3] VERIFICAR: IDs y prioridades",
            flush=True
        )

        esperados = [
            (t["ticket_id"], t["prioridad"])
            for t in estado["tickets"]
        ]

        encontrados = []
        formato_correcto = True

        lineas = [
            linea.strip().replace("**", "")
            for linea in estado["borrador"].splitlines()
            if linea.strip()
        ]

        # Permitir exclusivamente un encabezado conocido.
        if lineas and re.fullmatch(
            r"ID\s*\|\s*PRIORIDAD\s*\|\s*RECOMENDACI[ÓO]N",
            lineas[0],
            flags=re.IGNORECASE
        ):
            lineas = lineas[1:]

        for linea in lineas:

            linea = linea.strip().replace("**", "")

            if not linea:
                continue

            partes = re.fullmatch(
                r"(T-\d{3})\s*\|\s*(P[123])\s*\|\s*(.+)",
                linea
            )

            if not partes:
                formato_correcto = False
                break

            encontrados.append(
                (partes.group(1), partes.group(2))
            )

        valido = (
            formato_correcto
            and encontrados == esperados
        )

        registrar(
            "validacion",
            valido=valido,
            cantidad_esperada=len(esperados),
            cantidad_encontrada=len(encontrados)
        )

        return {
            "valido": valido,
            "validacion": (
                "IDs, prioridades y orden correctos"
                if valido else
                "Borrador rechazado: formato o datos incorrectos"
            )
        }

    grafo = StateGraph(EstadoSIGIA)

    grafo.add_node("consultar", consultar)
    grafo.add_node("redactar", redactar)
    grafo.add_node("verificar", verificar)

    grafo.add_edge(START, "consultar")
    grafo.add_edge("consultar", "redactar")
    grafo.add_edge("redactar", "verificar")
    if not con_aprobacion:
        grafo.add_edge("verificar", END)
        return grafo.compile()

    grafo.add_node("aprobar", solicitar_aprobacion)
    grafo.add_node("guardar", guardar_reporte)

    def ruta_validacion(estado):
        return "aprobar" if estado.get("valido") is True else END

    def ruta_aprobacion(estado):
        return "guardar" if estado.get("aprobado") is True else END

    grafo.add_conditional_edges(
        "verificar", ruta_validacion, ["aprobar", END]
    )

    grafo.add_conditional_edges(
        "aprobar", ruta_aprobacion, ["guardar", END]
    )

    grafo.add_edge("guardar", END)

    return grafo.compile(checkpointer=MemorySaver())
