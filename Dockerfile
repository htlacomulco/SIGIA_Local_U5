FROM unidad5-genai-mac-intel:2026.5

WORKDIR /app

COPY requirements.txt /tmp/requirements-sigia.txt

RUN python -m pip freeze > /tmp/base-constraints.txt && \
    python -m pip install --no-cache-dir \
    --constraint /tmp/base-constraints.txt \
    -r /tmp/requirements-sigia.txt && \
    python -m pip check

RUN python -c "import openvino; import openvino_genai; import langgraph; import langchain_core; import psutil; print('SIGIA LOCAL: ENTORNO VALIDADO')"

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV HF_HUB_OFFLINE=1
ENV TRANSFORMERS_OFFLINE=1
ENV LANGSMITH_TRACING=false
ENV LANGCHAIN_TRACING_V2=false
