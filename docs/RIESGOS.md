# Matriz de riesgos y controles - SIGIA Local U5

Escala:
- Probabilidad: 1 baja, 2 media, 3 alta.
- Impacto: 1 bajo, 2 medio, 3 alto.
- Nivel: probabilidad x impacto.

| ID | Riesgo | P | I | Inicial | Control | Estado |
|---|---|---:|---:|---:|---|---|
| R1 | Exposicion de datos por red | 2 | 3 | 6 | Docker sin red y guardrail obligatorio | Probado |
| R2 | Escritura no autorizada | 2 | 3 | 6 | Interrupcion HITL y aprobacion explicita | Probado |
| R3 | Datos incorrectos generados por IA | 3 | 3 | 9 | Herramientas deterministas y verificador | Probado parcialmente |
| R4 | Saturacion de CPU y RAM | 2 | 2 | 4 | INT8 y ejecucion secuencial | Medido |
| R5 | Alteracion del modelo | 2 | 3 | 6 | SHA256 y montaje de solo lectura | Parcial |
| R6 | Alteracion de auditoria | 2 | 2 | 4 | JSONL persistente y acceso local | Parcial |
| R7 | Instrucciones maliciosas | 1 | 3 | 3 | Tarea delimitada y datos sinteticos | Parcial |
| R8 | Fallo de reproduccion | 3 | 2 | 6 | Docker, Git y dependencias versionadas | Pendiente de prueba limpia |

## Mitigacion medida 1: formato del borrador

Antes: el verificador rechazo un borrador con encabezado.
Despues: acepto el encabezado conocido.
Resultado: 8 de 8 pruebas de regresion superadas.
Se mantuvieron los controles sobre IDs, prioridades y orden.

## Mitigacion medida 2: localidad

Antes: el guardrail rechazaba las interfaces virtuales inactivas.
Despues: comprueba estado, direcciones IP y rutas.
Red none: permitida.
Red bridge: bloqueada en la prueba directa.

## Mitigacion medida 3: escritura

Rechazo humano: flujo de escritura bloqueado.
Aprobacion humana: reporte creado.
La auditoria registra la decision y el SHA256 del reporte.

## Limitaciones

La auditoria no es inmutable.
La aprobacion no autentica la identidad del usuario.
El modelo puede generar recomendaciones incorrectas.
No se ha realizado una evaluacion exhaustiva de ataques.
Los niveles de riesgo son estimaciones cualitativas.
