# Resultados experimentales - SIGIA Local U5

Fecha: 17 de diciembre de 2026.

## Metodologia

Cuatro configuraciones de Qwen3-0.6B en CPU.
Tres ejecuciones del grafo y cinco preguntas por modelo.
Total: 32 evaluaciones.
Todos los experimentos se realizaron en Docker sin red.

## Resultados

| Modelo | RAM pico GiB | Latencia mediana s | Tokens/s | Grafo | Exactitud estricta | Contenido correcto |
|---|---:|---:|---:|---:|---:|---:|
| FP16 | 3.375 | 10.35 | 9.09 | 3/3 | 2/5 | 4/5 |
| INT8 | 1.847 | 7.85 | 11.50 | 3/3 | 2/5 | 4/5 |
| INT4 | 1.395 | 8.66 | 10.12 | 3/3 | 1/5 | 4/5 |
| INT4 propio | 1.262 | 7.63 | 14.95 | 0/3 | 0/5 | 4/5 |

La exactitud del contenido corresponde a una revision manual
posterior que admite respuestas con etiquetas o frases adicionales
cuando contienen el dato correcto.

## Decision tecnica

Se selecciona Qwen3-0.6B INT8 mediante OpenVINO GenAI en CPU.

Respecto a FP16:
- Reduccion de RAM pico: 45.27 por ciento.
- Reduccion de latencia: 24.15 por ciento.
- Incremento de velocidad: 26.51 por ciento.
- Misma integridad estructural y exactitud de contenido.

## Hallazgo

Los cuatro modelos respondieron incorrectamente la pregunta
sobre la cantidad de tickets abiertos.

SIGIA utiliza herramientas deterministas para consultar,
contar y priorizar los tickets. El modelo genera borradores,
pero no establece los resultados oficiales de esas operaciones.

## Limitaciones

Conjunto pequeno de casos sinteticos.
Las pruebas no constituyen una evaluacion general del modelo.
Las recomendaciones requieren revision humana.
La RAM pico corresponde al proceso Python.
La CPU pico corresponde al entorno Linux.
Las pruebas se realizaron en distintos momentos.

## Hipotesis

La seleccion inicial de INT8 queda respaldada para este
prototipo, considerando integridad, velocidad y memoria.

## Evidencias

evidencias/26_comparacion_modelos_sigia.txt

Los archivos JSON y los registros originales se conservan
en la carpeta experimental del 17 de diciembre de 2026.
