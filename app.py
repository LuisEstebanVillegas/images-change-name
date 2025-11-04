import os

ruta = r"C/Ruta"
prefijo = "foto"
inicio = 1
archivos = [f for f in os.listdir(ruta) if os.path.isfile(os.path.join(ruta, f))]
archivos.sort()

for i, nombre in enumerate(archivos, start=inicio):
    nombre_sin_ext, extension = os.path.splitext(nombre)

    nuevo_nombre = f"{prefijo}_{i}{extension}"

    ruta_antigua = os.path.join(ruta, nombre)
    ruta_nueva = os.path.join(ruta, nuevo_nombre)

    os.rename(ruta_antigua, ruta_nueva)
    print(f"{nombre}  ➜  {nuevo_nombre}")

print("Renombrado completado")