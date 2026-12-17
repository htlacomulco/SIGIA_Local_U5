# Politicas de gobernanza - SIGIA Local U5

## Politicas bloqueadas durante la operacion

1. Ejecutar mediante Docker con --network none.
2. Validar la localidad antes de cargar el modelo.
3. No utilizar APIs externas ni credenciales de nube.
4. Mantener codigo, tickets y modelos de solo lectura.
5. Escribir reportes exclusivamente en salidas/.
6. Exigir aprobacion humana explicita para guardar.
7. Rechazar borradores con IDs o prioridades incorrectos.
8. Registrar metadatos de las operaciones en auditoria JSONL.
9. No sobrescribir reportes existentes.

## Politicas ajustables por el responsable tecnico

- Modelo y precision, previa evaluacion.
- Limite de tokens.
- Conjunto de tickets sinteticos.
- Reglas deterministas de prioridad.
- Instrucciones de redaccion.
- Parametros de experimentacion.

## Control de cambios

Todo cambio requiere revision, pruebas de regresion
y registro mediante Git.

## Alcance

Estas restricciones se aplican al flujo operativo
y a la configuracion de Docker documentada.

No constituyen proteccion contra un administrador
del host que pueda modificar el codigo o la infraestructura.

El prototipo no debe utilizar datos reales o sensibles
sin una evaluacion adicional de seguridad y privacidad.
