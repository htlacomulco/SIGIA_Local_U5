---
name: guardar_reporte
description: Guarda un borrador validado previa aprobacion humana.
---

# Guardar reporte

## Objetivo

Crear un reporte local despues de la autorizacion humana.

## Requisitos obligatorios

- Borrador validado.
- Interrupcion HITL activa.
- Decision explicita de aprobar.

## Restricciones

- Escribir exclusivamente en salidas/.
- No sobrescribir archivos existentes.
- No modificar tickets.
- No enviar correos.
- No publicar informacion en internet.

## Auditoria

Registrar la decision humana, el nombre del reporte
y la huella SHA256 del archivo generado.

## Implementacion

src/aprobacion_local.py
