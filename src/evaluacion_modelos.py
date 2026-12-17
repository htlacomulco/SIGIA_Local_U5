"""Evaluacion experimental local de SIGIA U5."""

import json
import sys
import threading
import statistics
from pathlib import Path

import psutil

from guardrail_localidad import exigir_red_aislada
from motor_local import MotorLocal
from grafo_local import construir_grafo
import herramientas_locales as h


class Monitor:

    def __init__(self):

        self.proceso = psutil.Process()
        self.rss_pico = 0
        self.cpu_pico = 0
        self.parar = threading.Event()

        self.hilo = threading.Thread(
            target=self.muestrear,
            daemon=True
        )

    def muestrear(self):

        psutil.cpu_percent(None)

        while not self.parar.is_set():

            self.rss_pico = max(
                self.rss_pico,
                self.proceso.memory_info().rss
            )

            self.cpu_pico = max(
                self.cpu_pico,
                psutil.cpu_percent(None)
            )

            self.parar.wait(0.25)

    def __enter__(self):

        self.hilo.start()
        return self

    def __exit__(self, *args):

        self.parar.set()
        self.hilo.join()


def normalizar(texto):

    return texto.strip().strip(
        "*`"
    ).rstrip(".").strip().upper()


def principal():

    ruta = Path(sys.argv[1])
    nombre = ruta.name

    exigir_red_aislada()

    print(f"=== EVALUACION: {nombre} ===")

    repeticiones = []
    preguntas = []

    casos = [
        (
            "Cual es el estado del ticket T-201?",
            h.leer_ticket("T-201"),
            "ABIERTO"
        ),
        (
            "Cual es la prioridad del ticket T-202?",
            h.estimar_prioridad("T-202"),
            "P2"
        ),
        (
            "Cuantos tickets abiertos contiene la lista?",
            h.listar_tickets_abiertos(),
            "3"
        ),
        (
            "Cual es el ID del ticket de mayor prioridad?",
            h.priorizar_tickets_abiertos(),
            "T-201"
        ),
        (
            "Cual es el estado del ticket T-204?",
            h.leer_ticket("T-204"),
            "CERRADO"
        )
    ]

    with Monitor() as monitor:

        motor = MotorLocal(str(ruta), "CPU")

        agente = construir_grafo(motor)

        for numero in range(1, 4):

            print(f"\n=== REPETICION {numero} ===")

            try:

                resultado = agente.invoke({
                    "solicitud": (
                        "Genera un borrador de atencion "
                        "para todos los tickets abiertos, "
                        "respetando el orden de prioridad."
                    )
                })

                fila = {
                    "repeticion": numero,
                    "valido": resultado["valido"],
                    "borrador": resultado["borrador"],
                    **resultado["metricas"]
                }

                print(resultado["borrador"])
                print("Valido:", resultado["valido"])

            except Exception as error:

                fila = {
                    "repeticion": numero,
                    "valido": False,
                    "error": str(error)
                }

            repeticiones.append(fila)

        print("\n=== PREGUNTAS DE CONTROL ===")

        for numero, caso in enumerate(casos, 1):

            pregunta, contexto, esperada = caso

            mensajes = [
                {
                    "role": "system",
                    "content": (
                        "Responde solo el dato solicitado, "
                        "usando exclusivamente el contexto. "
                        "No escribas explicaciones."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        "Contexto: "
                        + json.dumps(
                            contexto,
                            ensure_ascii=False
                        )
                        + "\nPregunta: " + pregunta
                    )
                }
            ]

            try:

                resultado = motor.generar(
                    mensajes,
                    max_tokens=30
                )

                correcto = (
                    normalizar(resultado["respuesta"])
                    == esperada
                )

                fila = {
                    "caso": numero,
                    "pregunta": pregunta,
                    "esperada": esperada,
                    "correcto": correcto,
                    **resultado
                }

            except Exception as error:

                fila = {
                    "caso": numero,
                    "pregunta": pregunta,
                    "esperada": esperada,
                    "correcto": False,
                    "error": str(error)
                }

            preguntas.append(fila)

            print(json.dumps(
                fila,
                ensure_ascii=False
            ))

    medidas = [
        r for r in repeticiones
        if "segundos" in r
    ]

    resumen = {
        "modelo": nombre,
        "dispositivo": "CPU",
        "carga_s": motor.carga_s,
        "ram_carga_gib": motor.ram_modelo_gib,
        "rss_pico_gib": round(
            monitor.rss_pico / 1024**3,
            3
        ),
        "cpu_pico_vm": monitor.cpu_pico,
        "grafo_aciertos": sum(
            r["valido"] for r in repeticiones
        ),
        "preguntas_aciertos": sum(
            r["correcto"] for r in preguntas
        ),
        "latencia_mediana_s": (
            statistics.median(
                r["segundos"] for r in medidas
            ) if medidas else None
        ),
        "velocidad_mediana": (
            statistics.median(
                r["tokens_por_segundo"]
                for r in medidas
            ) if medidas else None
        ),
        "repeticiones": repeticiones,
        "preguntas": preguntas
    }

    archivo = (
        Path("/resultados")
        / f"{nombre}.json"
    )

    with archivo.open("x", encoding="utf-8") as f:
        json.dump(
            resumen,
            f,
            indent=2,
            ensure_ascii=False
        )

    print("\n=== RESUMEN ===")

    print(json.dumps({
        k: v for k, v in resumen.items()
        if k not in ("repeticiones", "preguntas")
    }, indent=2, ensure_ascii=False))

    print("EVALUACION FINALIZADA")


if __name__ == "__main__":
    principal()
