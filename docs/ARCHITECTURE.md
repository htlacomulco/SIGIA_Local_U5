# Arquitectura de SIGIA Local U5

## 1. Arquitectura anterior

```mermaid
flowchart TD
    A[Usuario] --> B[Agente SIGIA - LangGraph]
    B <--> C[Gemini API]
    B <--> D[Memoria local]
    B --> E[Herramientas]
    E --> F[Tickets sinteticos]
    E --> G[PyPI y MCP]
    E --> H[Gmail y Google Sheets]
    B --> I[Politicas y HITL]
```

El agente anterior dependia de un modelo remoto y
de servicios externos para determinadas tareas.

## 2. Arquitectura propuesta local

```mermaid
flowchart TD
    A[Usuario por terminal] --> B[Guardrail de entrada]
    B --> C{Entrada valida}
    C -->|No| D[Rechazo]
    C -->|Si| E[Agente LangGraph]
    E <--> F[Memoria local]
    E <--> G[OpenVINO GenAI]
    G <--> H[Qwen3 INT8 en CPU]
    E --> I[Politica de herramientas]
    I --> J[Consulta de tickets locales]
    J --> E
    E --> K[Borrador de reporte]
    K --> L{Aprobacion humana}
    L -->|Aprobar| M[Guardar reporte]
    L -->|Rechazar| N[Cancelar escritura]
    D --> O[Auditoria JSON local]
    M --> O
    N --> O
```

## 3. Flujo de ejecucion

1. El usuario solicita consultar los tickets abiertos.
2. El guardrail valida la solicitud.
3. LangGraph coordina la ejecucion.
4. OpenVINO realiza la inferencia local.
5. Las herramientas consultan los datos sinteticos.
6. El modelo genera un borrador.
7. El usuario aprueba o rechaza la escritura.
8. El resultado se registra en la auditoria local.

## 4. Frontera de confianza

- Ejecucion dentro de Docker Linux x86_64.
- Modelo ejecutado en CPU.
- Pesos montados en modo solo lectura.
- Red del contenedor deshabilitada.
- Sin puertos publicados para la aplicacion de terminal.
- Herramientas externas deshabilitadas en modo offline.
- Escritura limitada a directorios autorizados.
- Herramientas desconocidas rechazadas.
- Limite de pasos del agente.

## 5. Estado

Arquitectura propuesta.
Su funcionamiento sera validado durante la implementacion.
