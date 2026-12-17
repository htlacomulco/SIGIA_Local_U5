#!/usr/bin/env bash

set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
IMAGEN="sigia-local-u5:0.1"
MODELO="${SIGIA_MODELO_HOST:-$HOME/IA/unidad5_mac_intel/modelos/qwen3-0.6b-int8}"

echo "=== INSTALACION SIGIA LOCAL U5 ==="

docker info >/dev/null
echo "[OK] Docker disponible"

if ! docker image inspect "$IMAGEN" >/dev/null 2>&1; then
    if [ -n "${SIGIA_IMAGEN_TAR:-}" ]; then
        docker load -i "$SIGIA_IMAGEN_TAR"
    else
        echo "ERROR: Imagen SIGIA no disponible"
        exit 1
    fi
fi

docker image inspect "$IMAGEN" >/dev/null
echo "[OK] Imagen SIGIA disponible"

test -f "$MODELO/openvino_model.xml"
test -f "$MODELO/openvino_model.bin"
echo "[OK] Archivos del modelo disponibles"

printf '%s  %s\n' \
'182f4fc0409ce3296c6509d5a2926830df2f71c45de337eaa9a53778e9f48a64' \
"$MODELO/openvino_model.bin" \
| shasum -a 256 -c

echo "[OK] Integridad de pesos validada"

mkdir -p "$RAIZ/evidencias" "$RAIZ/salidas"

docker run --rm --pull never \
    --platform linux/amd64 \
    --network none \
    "$IMAGEN" \
    python -c '
from importlib.metadata import version
import openvino as ov

esperadas = {
    "langgraph": "1.2.25",
    "langchain-core": "1.9.4",
    "openvino": "2026.5.0",
    "openvino-genai": "2026.5.0.0"
}

for paquete, esperada in esperadas.items():
    actual = version(paquete)
    assert actual == esperada
    print("[OK]", paquete, actual)

assert "CPU" in ov.Core().available_devices
print("[OK] CPU disponible")
'

echo "[OK] Directorios preparados"
echo "INSTALACION COMPLETADA"
