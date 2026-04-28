import os
from PIL import Image

def identificar_formato_imagen(ruta_archivo):
    if not os.path.exists(ruta_archivo):
        return "Error: El archivo no existe."

    try:
        with Image.open(ruta_archivo) as img:
            # img.format devuelve el formato (PNG, JPEG, BMP, WEBP, etc.)
            formato = img.format
            return f"El archivo es una imagen de tipo: {formato}"
    except Exception:
        return "El archivo no es una imagen compatible o está dañado."


    
resultado = identificar_formato_imagen("imagen1.avif")
print(resultado)
resultado = identificar_formato_imagen("imagen2.jfif")
print(resultado)
resultado = identificar_formato_imagen("imagen3.png")
print(resultado)
