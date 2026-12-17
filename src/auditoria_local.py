"""Auditoria estructurada y local de SIGIA U5."""

import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

RAIZ = Path(__file__).resolve().parent.parent

ARCHIVO = RAIZ / "evidencias" / "auditoria.jsonl"


class Auditoria:

    def __init__(self):

        self.ejecucion_id = uuid4().hex

    def registrar(self, evento, **datos):

        registro = {
            "fecha_utc": datetime.now(
                timezone.utc
            ).isoformat(),
            "ejecucion_id": self.ejecucion_id,
            "evento": evento,
            **datos
        }

        with ARCHIVO.open(
            "a", encoding="utf-8"
        ) as f:

            f.write(
                json.dumps(
                    registro,
                    ensure_ascii=False,
                    allow_nan=False
                ) + "\n"
            )
