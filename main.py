"""Generador de presupuestos de consultoría en PDF e imagen."""
from pathlib import Path

from fpdf import FPDF
from PIL import Image, ImageDraw, ImageFont

# Carpeta donde está este archivo: así la plantilla se encuentra
# aunque el programa se ejecute desde otra carpeta.
CARPETA = Path(__file__).parent


def pedir_texto(mensaje):
    """Pide un texto y no acepta respuestas vacías."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("Este campo no puede quedar vacío.")


def pedir_numero(mensaje):
    """Pide un número entero mayor que cero."""
    while True:
        texto = input(mensaje).strip()
        if texto.isdecimal() and int(texto) > 0:
            return int(texto)
        print("Ingrese un número entero mayor que cero (ejemplo: 20).")


def generar_pdf(proyecto, horas, valor_hora, plazo):
    """Escribe los datos sobre la plantilla y guarda el PDF."""
    total = horas * valor_hora

    pdf = FPDF()  # hoja A4: 210 x 297 mm
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.image(str(CARPETA / "Template.png"), x=0, y=0, w=210, h=297)

    # Posiciones (x, y) en milímetros
    pdf.text(115, 145, proyecto)
    pdf.text(115, 160, str(horas))
    pdf.text(115, 175, str(valor_hora))
    pdf.text(115, 190, plazo)
    pdf.text(115, 205, str(total))

    salida = CARPETA / "Presupuesto.pdf"
    pdf.output(str(salida))
    return salida


def generar_imagen(proyecto, horas, valor_hora, plazo):
    """Escribe los datos sobre la plantilla y guarda la hoja como imagen."""
    imagen = Image.open(CARPETA / "Template.png").convert("RGBA")
    fondo = Image.new("RGBA", imagen.size, "white")
    imagen = Image.alpha_composite(fondo, imagen).convert("RGB")

    dibujo = ImageDraw.Draw(imagen)
    fuente = ImageFont.load_default(size=12)
    escala = imagen.width / 210  # convierte milímetros a píxeles

    datos = [proyecto, horas, valor_hora, plazo, horas * valor_hora]
    for dato, y in zip(datos, [145, 160, 175, 190, 205]):
        posicion = (115 * escala, y * escala)
        # "ls": la posición marca la base del texto, igual que en el PDF
        dibujo.text(posicion, str(dato), font=fuente, fill="black", anchor="ls")

    salida = CARPETA / "Presupuesto.png"
    imagen.save(salida)
    return salida


def main():
    proyecto = pedir_texto("Ingrese la descripción del proyecto: ")
    horas = pedir_numero("Ingrese el total de horas estimadas: ")
    valor_hora = pedir_numero("Ingrese el valor de la hora trabajada (USD): ")
    plazo = pedir_texto("Ingrese el tiempo estimado de entrega: ")

    salida = generar_pdf(proyecto, horas, valor_hora, plazo)
    imagen = generar_imagen(proyecto, horas, valor_hora, plazo)
    print("¡Presupuesto generado exitosamente!")
    print(f"PDF: {salida}")
    print(f"Imagen: {imagen}")


if __name__ == "__main__":
    main()
