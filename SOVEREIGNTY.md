# Declaracion de soberania - SIGIA Local U5

Fecha: 17 de diciembre de 2026.

## 1. Finalidad

Prototipo academico de un agente de soporte informatico
que consulta, prioriza y redacta borradores sobre tickets
sinteticos mediante inteligencia artificial local.

## 2. Control de infraestructura

- MacBook Pro Intel Core i7-8850H.
- 16 GiB de RAM fisica.
- Docker Linux x86_64.
- OpenVINO GenAI en CPU.
- Qwen3-0.6B INT8.
- LangGraph para la orquestacion.

## 3. Localidad

La tarea principal se ejecuta mediante Docker sin red.
No requiere Gemini, OpenAI, LangSmith ni servicios MCP externos.
No publica puertos HTTP.
Se verifico que no habia puertos TCP en escucha.
Se completo la tarea con el WiFi del host apagado.

La instalacion inicial y obtencion de modelos o dependencias
pueden requerir conectividad previamente autorizada.

## 4. Estados de los datos

En reposo:
Tickets, modelos, habilidades, reportes y auditorias
almacenados localmente.

En uso:
Procesamiento dentro del contenedor Linux mediante CPU.

En transito:
Comunicacion interna entre componentes del programa.
Sin transferencia de tickets a servicios externos
durante la ejecucion documentada.

## 5. Controles implementados

- Red Docker deshabilitada.
- Guardrail obligatorio de localidad.
- Habilidades autorizadas mediante manifiesto SHA256.
- Verificacion de integridad del modelo.
- Codigo y datos montados en solo lectura.
- Priorizacion determinista.
- Verificacion de IDs y prioridades.
- Aprobacion humana obligatoria para guardar reportes.
- Auditoria persistente JSONL.
- Inventario de software SPDX 2.3.
- Control de cambios mediante Git.

## 6. Evidencias

- Ejecucion de SIGIA con WiFi desactivado.
- Inspeccion de red y puertos.
- Pruebas positivas y negativas de localidad.
- Pruebas de habilidades originales y alteradas.
- Pruebas del modelo original y sustituido.
- Aprobacion y rechazo de escritura.
- Comparacion experimental de cuatro modelos.
- Ocho pruebas de regresion.

## 7. Decision de liberacion

GO: demostracion academica controlada con datos sinteticos.

NO-GO: uso en produccion con informacion personal,
institucional sensible o decisiones autonomas de alto impacto.

## 8. Limitaciones y riesgos residuales

La auditoria no es inmutable.
La aprobacion humana no autentica identidades.
Los hashes no constituyen una firma del proveedor.
Las recomendaciones requieren revision profesional.
El modelo puede generar informacion incorrecta.
El rendimiento depende del hardware.
El SBOM no sustituye una evaluacion de vulnerabilidades.
No se ha realizado una prueba exhaustiva de seguridad.

## 9. Aprendizajes

1. Separar las operaciones deterministas de la
   generacion de lenguaje reduce errores verificables.

2. La localidad debe sustentarse con controles y
   pruebas de infraestructura, no solo con una declaracion.

3. La cuantizacion permite adaptar el consumo del modelo
   al hardware, pero exige evaluar su calidad.

## 10. Responsable

Humberto Tlacomulco.

Proyecto academico de Unidad 5.
