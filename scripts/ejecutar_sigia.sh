#!/usr/bin/env bash

set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"

MODELO="${SIGIA_MODELO_HOST:-$HOME/IA/unidad5_mac_intel/modelos/qwen3-0.6b-int8}"

mkdir -p "$RAIZ/salidas"

exec docker run --rm -i --pull never \
  --platform linux/amd64 \
  --name sigia-local-u5-demo \
  --network none \
  -e TZ=America/Mexico_City \
  -e LANG=C.UTF-8 \
  -e LC_ALL=C.UTF-8 \
  -e PYTHONUTF8=1 \
  -e PYTHONUNBUFFERED=1 \
  -e PYTHONDONTWRITEBYTECODE=1 \
  -e HF_HUB_OFFLINE=1 \
  -e TRANSFORMERS_OFFLINE=1 \
  -v "$RAIZ/src:/app/src:ro" \
  -v "$RAIZ/datos:/app/datos:ro" \
  -v "$RAIZ/salidas:/app/salidas:rw" \
  -v "$MODELO:/modelos/qwen3-0.6b-int8:ro" \
  -v "$RAIZ/evidencias:/app/evidencias:rw" \
  -v "$RAIZ/skills:/app/skills:ro" \
  -v "$RAIZ/config:/app/config:ro" \
  -w /app/src \
  sigia-local-u5:0.1 \
  python main.py
