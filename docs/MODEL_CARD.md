# Ficha del modelo - SIGIA Local U5

## Modelo original

- Nombre: Qwen3-0.6B.
- Desarrollador: Qwen.
- Parametros: aproximadamente 600 millones.
- Licencia: Apache-2.0.
- Tipo: modelo causal de generacion de texto.

https://huggingface.co/Qwen/Qwen3-0.6B

## Variante seleccionada

- Repositorio: OpenVINO/Qwen3-0.6B-int8-ov.
- Formato: OpenVINO IR.
- Precision: INT8 asimetrica.
- Compresion: NNCF.
- Runtime: OpenVINO GenAI.
- Dispositivo: CPU.

https://huggingface.co/OpenVINO/Qwen3-0.6B-int8-ov

## Integridad

Archivo verificado: openvino_model.bin

SHA-256:
182f4fc0409ce3296c6509d5a2926830df2f71c45de337eaa9a53778e9f48a64

Resultado de verificacion: OK.

## Limitaciones

El modelo puede producir alucinaciones, errores de
razonamiento y seleccionar herramientas incorrectas.

Las acciones requieren validacion determinista,
politicas de seguridad y aprobacion humana cuando
corresponda.

La calidad especifica de SIGIA sera evaluada mediante
pruebas funcionales.
