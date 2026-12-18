# SIGIA Local U5

Sistema Inteligente de Gestion de Incidencias y Atencion.

Proyecto academico de IA agentica local.
INFOTEC - Intel.
Autor: Humberto Tlacomulco.

## Objetivo

Consultar y priorizar tickets sinteticos de soporte
tecnico y generar borradores de atencion mediante
un modelo de lenguaje ejecutado localmente.

## Arquitectura

Tickets locales -> herramientas deterministas ->
LangGraph -> OpenVINO GenAI -> verificacion ->
aprobacion humana -> reporte y auditoria.

## Tecnologia

- Python.
- LangGraph 1.2.25.
- LangChain Core 1.9.4.
- OpenVINO 2026.5.0.
- OpenVINO GenAI 2026.5.0.0.
- Qwen3-0.6B INT8.
- Docker Linux amd64.
- Inferencia en CPU.

## Requisitos

- Docker operativo.
- Imagen sigia-local-u5:0.1 previamente preparada.
- Modelo Qwen3-0.6B INT8 del kit de la Unidad 5.
- Sistema compatible con Linux amd64 dentro de Docker.

Equipo experimental: MacBook Pro Intel Core i7-8850H,
16 GiB de RAM fisica y 7.75 GiB disponibles para Linux.

No se requieren llaves API.

## Instalacion

Desde la carpeta del proyecto:

    bash scripts/instalar_sigia.sh

El instalador verifica Docker, imagen, modelo,
checksum, dependencias y dispositivo CPU.

Ruta predeterminada del modelo:

    ~/IA/unidad5_mac_intel/modelos/qwen3-0.6b-int8

Para utilizar otra ubicacion:

    export SIGIA_MODELO_HOST="/ruta/al/modelo"

La carpeta debe contener el modelo original autorizado.

## Preparacion de la imagen

Si se dispone de la imagen base de la Unidad 5:

    docker build --platform linux/amd64 -t sigia-local-u5:0.1 .

Alternativamente, se puede importar una copia de la
imagen previamente validada:

    export SIGIA_IMAGEN_TAR="/ruta/imagen-sigia.tar"
    bash scripts/instalar_sigia.sh

La preparacion inicial de dependencias puede requerir
internet. La ejecucion operativa no lo requiere.

## Ejecucion

    bash scripts/ejecutar_sigia.sh

El sistema consulta tres tickets abiertos,
genera un borrador y verifica IDs, prioridades
y orden.

Cuando solicite aprobacion humana, escribir:

    aprobar

O bien:

    rechazar

La aprobacion permite guardar el reporte local.
El rechazo bloquea la escritura.

## Politica de localidad

- Red Docker deshabilitada.
- Sin servicios externos durante la tarea principal.
- Sin puertos publicados.
- Modelo, codigo, configuracion y datos de solo lectura.
- Validacion de integridad antes de la inferencia.
- Habilidades autorizadas mediante manifiesto.
- Auditoria estructurada en JSONL.
- Aprobacion humana obligatoria para guardar.

## Resultados

La configuracion INT8 fue seleccionada tras comparar
FP16, INT8, INT4 e INT4 propio.

INT8 obtuvo tres de tres ejecuciones estructuralmente
validas, 1.847 GiB de RAM pico del proceso y una
latencia mediana de 7.85 segundos en el benchmark.

Las herramientas deterministas calculan los datos
oficiales. El modelo solamente redacta borradores.

## Estructura

- src/: codigo del agente.
- datos/: tickets sinteticos.
- config/: manifiestos de integridad.
- skills/: habilidades locales.
- tests/: pruebas de regresion.
- scripts/: instalacion, ejecucion y SBOM.
- docs/: arquitectura, experimentacion y riesgos.
- evidencias/: registros locales.
- salidas/: reportes aprobados.

## Gobernanza

Consultar:

- SOVEREIGNTY.md
- SBOM.spdx.json
- docs/LOCALITY.md
- docs/HARDWARE_PLAN.md
- docs/MODEL_CARD.md
- docs/RESULTADOS_EXPERIMENTALES.md
- docs/RIESGOS.md
- docs/POLITICAS.md

## Limitaciones

Prototipo academico con datos sinteticos.

El modelo puede cometer errores de interpretacion
y conteo. Los borradores requieren revision humana.

No esta autorizado para operacion productiva.

Los pesos del modelo, imagen Docker, credenciales,
auditorias privadas y reportes generados no se
incluyen en el repositorio publico.


## Procedencia y descarga del modelo

- [Modelo original Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B)
- [Modelo optimizado OpenVINO Qwen3-0.6B INT8](https://huggingface.co/OpenVINO/Qwen3-0.6B-int8-ov)
- [Ficha tecnica del modelo](docs/MODEL_CARD.md)

La variante INT8 fue seleccionada mediante evaluacion experimental.

Para la ejecucion debe utilizarse la copia autorizada del modelo,
preparada en la Unidad 5 y validada mediante el manifiesto SHA-256.
Una nueva descarga debe verificarse antes de sustituir dicha copia.

## Evidencias fotograficas

### Figura 02. Perfil de hardware y modelos disponibles

![Perfil de hardware](docs/capturas/02_SIGIA_Local_Perfil_Hardware_Modelos.png)

### Figura 12. Intervencion humana HITL

![Aprobacion humana](docs/capturas/12_SIGIA_HITL_Pausa_Aprobacion.png)

### Figura 17. Validacion integral de auditoria

![Auditoria](docs/capturas/17_SIGIA_Auditoria_Integral_Validada.png)

### Figura 24. Ejecucion sin Wi-Fi

![Ejecucion offline](docs/capturas/24_SIGIA_Reporte_Generado_Sin_WiFi.png)

### Figura 35. Validacion del SBOM

![SBOM](docs/capturas/35_SIGIA_SBOM_Componentes_Validados.png)

### Figura 44. Reproducibilidad

![Reproducibilidad](docs/capturas/Figura_44_Validacion_Reproducibilidad.png)

### Figura 46. Publicacion verificada en GitHub

![Publicacion](docs/capturas/Figura_46_Publicacion_GitHub.png)

## Video demostrativo y entrega academica

- [Video demostrativo SIGIA Local U5](https://drive.google.com/file/d/1zI3MDeL-_jY0IcIn2YhUYg8sRGRrRa-3/view?usp=share_link)
- [Carpeta de entrega completa](https://drive.google.com/drive/folders/1VqdQJQl6K935DxbBDKD_LT3YxdYOFgLn?usp=share_link)

La carpeta de entrega contiene el reporte final, codigo fuente,
checksum SHA-256, video y evidencias tecnicas y fotograficas.

## Version experimental validada

Commit: 5d2097ccdf90b21e56161da38eeeac4bf5594355

El paquete original y el reporte corresponden a esta version.
Las actualizaciones documentales posteriores no modifican
el comportamiento del agente ni sus resultados experimentales.

