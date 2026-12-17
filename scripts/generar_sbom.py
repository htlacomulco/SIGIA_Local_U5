"""Generador de inventario SPDX 2.3 para SIGIA U5."""

import json
import os
import subprocess

from datetime import datetime, timezone
from importlib.metadata import distributions
from uuid import uuid4


def paquete(identificador, nombre, version):

    return {
        "SPDXID": identificador,
        "name": nombre,
        "versionInfo": version,
        "downloadLocation": "NOASSERTION",
        "filesAnalyzed": False,
        "licenseConcluded": "NOASSERTION",
        "licenseDeclared": "NOASSERTION",
        "copyrightText": "NOASSERTION"
    }


imagen = paquete(
    "SPDXRef-Imagen-SIGIA",
    "sigia-local-u5",
    "0.1"
)

imagen["comment"] = (
    "Identificador de imagen Docker: "
    + os.environ.get("SIGIA_IMAGE_ID", "NOASSERTION")
)

paquetes = [imagen]

relaciones = [{
    "spdxElementId": "SPDXRef-DOCUMENT",
    "relationshipType": "DESCRIBES",
    "relatedSpdxElement": "SPDXRef-Imagen-SIGIA"
}]


def agregar(identificador, nombre, version):

    paquetes.append(
        paquete(identificador, nombre, version)
    )

    relaciones.append({
        "spdxElementId": "SPDXRef-Imagen-SIGIA",
        "relationshipType": "CONTAINS",
        "relatedSpdxElement": identificador
    })


python = sorted({
    (d.metadata["Name"], d.version)
    for d in distributions()
    if d.metadata["Name"]
}, key=lambda x: x[0].lower())

for numero, (nombre, version) in enumerate(python, 1):

    agregar(
        f"SPDXRef-Python-{numero}",
        nombre,
        version
    )


linux = subprocess.check_output(
    [
        "dpkg-query",
        "-W",
        "-f=${binary:Package}\t${Version}\t${db:Status-Status}\n"
    ],
    text=True
)

numero = 0

for linea in linux.splitlines():

    nombre, version, estado = linea.split("\t")

    if estado != "installed":
        continue

    numero += 1

    agregar(
        f"SPDXRef-Linux-{numero}",
        nombre,
        version
    )


sbom = {
    "spdxVersion": "SPDX-2.3",
    "dataLicense": "CC0-1.0",
    "SPDXID": "SPDXRef-DOCUMENT",
    "name": "SIGIA-Local-U5-SBOM",
    "documentNamespace": (
        "https://example.invalid/sigia/sbom/"
        + str(uuid4())
    ),
    "creationInfo": {
        "created": datetime.now(
            timezone.utc
        ).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "creators": [
            "Tool: SIGIA-U5-SBOM-1.0"
        ]
    },
    "packages": paquetes,
    "relationships": relaciones
}

print(json.dumps(
    sbom,
    ensure_ascii=False,
    indent=2
))
