# SIGIA Local U5

## Problema

La gestión de incidentes requiere consultar, clasificar
y resumir información contenida en tickets.

La dependencia de servicios externos de IA introduce
riesgos de disponibilidad, costo y exposición de datos.

## Brecha

El proyecto SIGIA anterior utiliza Gemini y servicios
externos para determinadas funciones del agente.

## Propuesta

Desarrollar una versión con inferencia local mediante
OpenVINO GenAI y orquestación con LangGraph.

## Objetivo

Consultar tickets, identificar prioridades y generar
reportes locales con aprobación humana.

## Alcance funcional

- Consultar tickets sintéticos.
- Identificar tickets abiertos.
- Estimar prioridades.
- Generar borradores de reportes.
- Solicitar aprobación humana antes de guardar reportes.
- Registrar eventos de auditoría local.

## Fuera de alcance

- Enviar correos electrónicos reales.
- Consultar servicios externos en modo offline.
- Modificar sistemas institucionales reales.
- Procesar datos personales reales.
- Ejecutar acciones sin autorización.

## Criterios de aceptación

- Inferencia real en CPU mediante OpenVINO.
- Tarea principal completada sin conexión a internet.
- Herramientas locales controladas.
- Aprobación humana verificable.
- Auditoría estructurada.
- Instalación reproducible desde el README.

Estado: requisitos definidos; implementación y pruebas pendientes.
