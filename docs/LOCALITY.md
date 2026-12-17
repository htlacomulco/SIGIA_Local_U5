# Declaración de localidad

## Clasificación propuesta

Agente con inferencia local y capacidad de operación
offline para su tarea principal (offline-capable).

## Componentes previstos como locales

- Interfaz por terminal.
- Orquestación LangGraph.
- Modelo de lenguaje Qwen3.
- Motor OpenVINO GenAI.
- Herramientas de consulta.
- Datos sintéticos.
- Memoria.
- Políticas de seguridad.
- Aprobación humana.
- Registro de auditoría.
- Generación de reportes.

## Restricciones

La ejecución demostrada deberá realizarse dentro de
un contenedor Docker con --network none.

Las herramientas que requieren servicios externos
no estarán disponibles en el modo offline.

## Dependencias externas

La preparación inicial requiere descargar las
dependencias de software y los modelos.

Estas descargas deberán realizarse antes de la
demostración sin conexión.

## Verificación pendiente

- Inspección de puertos.
- Comprobación del aislamiento de red.
- Ejecución con Wi-Fi desactivado.
- Repetición de la tarea principal.
- Inspección de los registros de auditoría.

La localidad por sí sola no garantiza soberanía,
privacidad ni seguridad. Estas propiedades requieren
controles adicionales y evidencia verificable.
