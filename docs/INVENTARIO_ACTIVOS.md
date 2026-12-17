# Inventario de activos - SIGIA Local U5

| Activo | Identificacion | Ubicacion | Proteccion |
|---|---|---|---|
| Hardware | MacBook Pro Intel i7-8850H | Host | Acceso local |
| Sistema | Docker Linux amd64 | Host | Red aislada |
| Imagen SIGIA | sigia-local-u5:0.1 | Docker | Versionada |
| Orquestador | LangGraph 1.2.25 | Contenedor | Local |
| Biblioteca | LangChain Core 1.9.4 | Contenedor | Local |
| Runtime | OpenVINO 2026.5.0 | Contenedor | Local |
| Inferencia | OpenVINO GenAI 2026.5.0.0 | Contenedor | CPU |
| Modelo | Qwen3-0.6B INT8 | /modelos | Solo lectura |
| Datos | tickets.json | datos/ | Sinteticos, solo lectura |
| Codigo | Python | src/ | Solo lectura, Git |
| Reportes | Markdown | salidas/ | HITL obligatorio |
| Auditoria | JSONL | evidencias/ | Persistencia local |
| Pruebas | Python y registros | tests/ y evidencias/ | Regresion |
| Documentacion | Markdown | docs/ | Versionada |

## Integridad del modelo seleccionado

SHA256 registrado del archivo openvino_model.bin:

182f4fc0409ce3296c6509d5a2926830df2f71c45de337eaa9a53778e9f48a64

## Componentes funcionales

Seis componentes locales:
1. Orquestacion.
2. Inferencia.
3. Herramientas y datos.
4. Autorizacion humana.
5. Auditoria.
6. Resultados.

No se requieren servicios externos durante la tarea principal.

El inventario de dependencias completo se documentara
por separado mediante el SBOM.
