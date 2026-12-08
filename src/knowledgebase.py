
from pathlib import Path


def read_knowledge(ruta_archivo):
    archivo = Path(ruta_archivo)

    # Verificar que el archivo exista
    if not archivo.exists():
        raise FileNotFoundError(
            f"No se encontró la base de conocimiento: {archivo}"
        )

    # Leer el contenido del archivo
    contenido = archivo.read_text(encoding="utf-8").strip()

    # Verificar que no esté vacío
    if not contenido:
        raise ValueError("La base de conocimiento está vacía.")

    return contenido
