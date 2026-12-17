"""Verificacion de integridad del modelo autorizado."""

import hashlib
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

MANIFEST = RAIZ / "config" / "modelo_int8_manifest.json"

BIN_SHA256 = (
    "182f4fc0409ce3296c6509d5a2926830df"
    "2f71c45de337eaa9a53778e9f48a64"
)


def sha256_archivo(archivo):

    huella = hashlib.sha256()

    with archivo.open("rb") as f:

        for bloque in iter(
            lambda: f.read(4 * 1024 * 1024),
            b""
        ):
            huella.update(bloque)

    return huella.hexdigest()


def inventariar(ruta):

    ruta = Path(ruta)

    if not ruta.is_dir():
        raise FileNotFoundError(ruta)

    archivos = {}

    for archivo in sorted(ruta.rglob("*")):

        if archivo.name == ".DS_Store":
            continue

        if archivo.is_symlink():
            raise PermissionError(
                "Enlace simbolico no permitido"
            )

        if archivo.is_file():

            nombre = archivo.relative_to(
                ruta
            ).as_posix()

            archivos[nombre] = {
                "bytes": archivo.stat().st_size,
                "sha256": sha256_archivo(archivo)
            }

    return archivos


def verificar_modelo(ruta):

    manifest = json.loads(
        MANIFEST.read_text(encoding="utf-8")
    )

    if manifest["modelo"] != "qwen3-0.6b-int8":
        raise PermissionError("Modelo no autorizado")

    esperados = manifest["archivos"]

    if (
        esperados.get("openvino_model.bin", {})
        .get("sha256") != BIN_SHA256
    ):
        raise PermissionError(
            "Hash de referencia no autorizado"
        )

    actuales = inventariar(ruta)

    if actuales != esperados:
        raise PermissionError(
            "Integridad del modelo incorrecta"
        )

    return {
        "modelo": manifest["modelo"],
        "archivos_verificados": len(actuales),
        "sha256_bin": BIN_SHA256
    }
