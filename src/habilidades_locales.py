"""Validacion de habilidades locales de SIGIA."""

import json
import hashlib
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

PERMITIDAS = {
    "priorizar_tickets",
    "redactar_borrador",
    "guardar_reporte"
}


def cargar_habilidades(raiz=RAIZ):

    raiz = Path(raiz).resolve()

    manifest = json.loads(
        (raiz / "config" / "skills_manifest.json")
        .read_text(encoding="utf-8")
    )

    if manifest["version"] != 1:
        raise ValueError("Version no autorizada")

    registro = manifest["skills"]

    if set(registro) != PERMITIDAS:
        raise PermissionError(
            "Habilidades no autorizadas o faltantes"
        )

    habilidades = {}

    for nombre in sorted(PERMITIDAS):

        archivo = (
            raiz / "skills" / nombre / "SKILL.md"
        )

        if not archivo.resolve().is_relative_to(
            (raiz / "skills").resolve()
        ):
            raise PermissionError("Ruta no permitida")

        datos = archivo.read_bytes()

        huella = hashlib.sha256(datos).hexdigest()

        if huella != registro[nombre]["sha256"]:
            raise PermissionError(
                f"Integridad incorrecta: {nombre}"
            )

        contenido = datos.decode("utf-8")

        if not contenido.startswith(
            f"---\nname: {nombre}\n"
        ):
            raise ValueError(
                f"Metadatos incorrectos: {nombre}"
            )

        habilidades[nombre] = contenido

    return habilidades


def prompt_de_redaccion(habilidades=None):

    if habilidades is None:
        habilidades = cargar_habilidades()

    contenido = habilidades["redactar_borrador"]

    _, separador, prompt = contenido.partition(
        "\n## Prompt de sistema\n\n"
    )

    if not separador or not prompt.strip():
        raise ValueError("Prompt de redaccion invalido")

    return prompt.strip()
