# Plan de hardware - SIGIA Local U5

## Equipo

- MacBook Pro Intel.
- Procesador Intel Core i7-8850H.
- 6 nucleos fisicos y 12 hilos.
- RAM fisica: 16 GiB.
- RAM Linux en Docker: 7.75 GiB.
- RAM disponible durante el perfilado: 7.17 GiB.
- GPU Intel UHD Graphics 630.
- GPU AMD Radeon Pro 560X.
- NPU no detectada.

## Entorno efectivo

- Plataforma: Linux x86_64 mediante Docker.
- OpenVINO: 2026.5.0.
- OpenVINO GenAI: 2026.5.0.0.
- Dispositivo detectado: CPU.
- Tier efectivo: A.

## Medicion de modelos

| Precision | XML MiB | BIN MiB |
|---|---:|---:|
| FP16 | 2.43 | 1136.88 |
| INT8 | 2.62 | 570.04 |
| INT4 | 2.76 | 408.32 |
| INT4 propio | 2.56 | 365.62 |

## Estimacion de memoria de pesos

600 millones de parametros x 8 bits / 8
= aproximadamente 600 MB decimales.

Los pesos INT8 medidos ocupan 570.04 MiB.

La memoria total de ejecucion incluye tambien el runtime,
el contexto, la cache KV, el agente y sus herramientas.

## Decision inicial

Modelo Qwen3-0.6B INT8.
Runtime OpenVINO GenAI.
Dispositivo CPU.

INT8 reduce aproximadamente 49.86 por ciento el tamano
del archivo BIN respecto a FP16.

En la practica Escriba logro 5 de 5 aciertos,
10 tokens por segundo y 0.70 GiB de RAM incremental.

Estos valores son antecedentes experimentales.
No sustituyen las mediciones especificas de SIGIA.

## Alternativas

Si el modelo no completa correctamente las tareas,
se evaluaran otras precisiones o modelos compatibles.

Se limitara el contexto antes de incrementar el consumo
de memoria.

Una alternativa en nube requeriria autorizacion,
datos apropiados y una nueva declaracion de localidad.
No se utilizara para la demostracion offline.

## Evidencia

evidencias/02_perfil_hardware_modelos.txt
evidencias/03_hash_modelo_int8.txt

Estado: hardware validado; rendimiento de SIGIA pendiente.
