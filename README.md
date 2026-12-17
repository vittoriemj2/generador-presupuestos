# Generador de presupuestos en PDF

Programa en Python que pide los datos de un proyecto, calcula el total y genera un presupuesto en PDF y en imagen sobre una plantilla.

Proyecto realizado durante la Semana de Python en la Práctica de Daxus Latam.

## Ejemplo del resultado

![Presupuesto de ejemplo](ejemplo.png)

## Cómo usarlo

Necesitas Python 3 instalado.

```bash
pip install -r requirements.txt
python main.py
```

El programa pregunta la descripción del proyecto, las horas estimadas, el valor por hora y el tiempo de entrega. Los archivos `Presupuesto.pdf` y `Presupuesto.png` se guardan en la misma carpeta.

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `main.py` | El código del programa |
| `Template.png` | La plantilla de fondo |
| `requirements.txt` | Las librerías necesarias |
| `ejemplo.png` | Imagen de muestra para este README |

## Qué practiqué

Variables, `input()`, conversión de tipos, cálculos, funciones y generación de PDF con `fpdf2` y edición de imágenes con `Pillow`.
