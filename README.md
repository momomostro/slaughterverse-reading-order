# Slaughterverse Reading Order

Guía visual de lectura para **Something Is Killing the Children**, **House of Slaughter** y **Fall of the House of Slaughter**.

## Contenido del proyecto

- `index.html`: página con la guía visual y el orden de lectura.
- `manifest.json`: listado de títulos, detalles, ISBN, fuentes y nombres de archivo de las portadas.
- `download_images.py`: script para descargar las imágenes de portada en la carpeta local.
- `assets/covers/`: carpeta donde se guardan las portadas descargadas.

## Requisitos

- Python 3
- Conexión a internet para descargar las portadas

## Descargar las portadas

Abre Terminal y entra en la carpeta del proyecto. Después ejecuta:

```bash
python3 -m pip install requests beautifulsoup4
python3 download_images.py
```

El script crea automáticamente `assets/covers/` y descarga las imágenes disponibles. Los archivos que no se puedan descargar aparecerán como pendientes en la Terminal; en esos casos, revisa el campo `source` correspondiente en `manifest.json` y descarga la imagen manualmente.

No cambies los nombres de los archivos de portada: `index.html` espera encontrar cada imagen con el nombre indicado en `manifest.json`.


## Notas sobre las portadas

Las portadas pertenecen a sus respectivos titulares de derechos y editoriales. Este proyecto las utiliza como referencia visual para identificar las publicaciones.
