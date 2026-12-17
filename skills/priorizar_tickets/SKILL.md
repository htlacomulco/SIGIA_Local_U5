---
name: priorizar_tickets
description: Consulta y prioriza tickets abiertos usando reglas locales.
---

# Priorizar tickets

## Objetivo

Recuperar los tickets abiertos y ordenarlos segun su prioridad.

## Herramientas autorizadas

- listar_tickets_abiertos
- leer_ticket
- estimar_prioridad
- priorizar_tickets_abiertos

## Restricciones

- Utilizar datos locales de solo lectura.
- Excluir tickets cerrados.
- Calcular las prioridades mediante codigo determinista.
- No modificar los tickets.
- No utilizar internet.

## Implementacion

src/herramientas_locales.py
