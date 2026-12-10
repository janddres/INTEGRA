#!/usr/bin/env python3

"""Este objeto se utilizará para leer las consulstas desde archivos txt"""

# Importamos Path para trabajar con rutas de archivos y carpetas.
# https://docs.python.org/3/library/pathlib.html
from pathlib import Path

# Ruta de la carpeta donde se encuentran las consultas
def read_queries(folder_path):
    """Lee todos los archivos txt de la carpeta inbox.
    Devuelve una lista de diccionarios con Id, archivo y consulta"""

    # Convertimos la ruta recibida en un objeto Path.
    folder = Path(folder_path)
    queries = []

    #validación si existe la carpeta en la ruta
    if not folder.exists():
        raise FileNotFoundError(
            f"No se encontró la carpeta: {folder}"
        )

    # Buscamos los archivos TXT y los ordenamos.
    files = sorted(folder.glob("*.txt"))

    # Verificar que haya archivos txt
    if not files:
        print("AVISO: No se encontraron archivos TXT")
        return queries

    # Leemos cada archivo.
    for file in files:
        content = file.read_text(encoding="utf-8").strip()

        # Ignorar archivos vacíos
        if not content:
            continue

        queries.append({
            "id": file.stem,
            "question": content
        })

    return queries
