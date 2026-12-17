"""Motor de inferencia local de SIGIA U5."""

import re
import time
from pathlib import Path

import psutil
import openvino as ov
import openvino_genai as genai


class MotorLocal:

    def __init__(self, ruta, dispositivo="CPU"):

        self.ruta = Path(ruta)
        self.dispositivo = dispositivo
        self.nombre = self.ruta.name

        for archivo in [
            "openvino_model.xml",
            "openvino_model.bin"
        ]:
            if not (self.ruta / archivo).is_file():
                raise FileNotFoundError(archivo)

        disponibles = ov.Core().available_devices

        if dispositivo not in disponibles:
            raise RuntimeError(
                f"Dispositivo no disponible: {dispositivo}"
            )

        proceso = psutil.Process()
        ram_antes = proceso.memory_info().rss

        inicio = time.perf_counter()

        self.pipe = genai.LLMPipeline(
            str(self.ruta),
            dispositivo
        )

        self.carga_s = round(
            time.perf_counter() - inicio, 2
        )

        self.ram_modelo_gib = round(
            max(0, proceso.memory_info().rss - ram_antes)
            / 1024**3, 3
        )

        self.tokenizer = self.pipe.get_tokenizer()

    def generar(self, mensajes, max_tokens=150):

        prompt = self.tokenizer.apply_chat_template(
            mensajes,
            add_generation_prompt=True,
            extra_context={"enable_thinking": False}
        )

        config = genai.GenerationConfig()
        config.max_new_tokens = max_tokens
        config.do_sample = False
        config.repetition_penalty = 1.1
        config.apply_chat_template = False

        inicio = time.perf_counter()

        resultado = self.pipe.generate(
            [prompt], config
        )

        segundos = time.perf_counter() - inicio

        texto = resultado.texts[0]

        texto = re.sub(
            r"<think>.*?</think>",
            "",
            texto,
            flags=re.DOTALL
        ).strip()

        if "<think>" in texto or not texto:
            raise RuntimeError(
                "Respuesta vacia o razonamiento incompleto"
            )

        pm = resultado.perf_metrics

        return {
            "respuesta": texto,
            "modelo": self.nombre,
            "dispositivo": self.dispositivo,
            "segundos": round(segundos, 2),
            "tokens_entrada": pm.get_num_input_tokens(),
            "tokens_salida": pm.get_num_generated_tokens(),
            "tokens_por_segundo": round(
                pm.get_throughput().mean, 2
            ),
            "ttft_ms": round(
                pm.get_ttft().mean, 2
            ),
            "carga_s": self.carga_s,
            "ram_modelo_gib": self.ram_modelo_gib
        }
