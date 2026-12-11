#!/usr/bin/env python3

"""main del proyecto"""

import json
from pathlib import Path

from reader import read_queries
from n8nClient import n8nClient


# Configuración - obtiene la ubicacion actual del archivo y sube un nivel en el path
CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

CARPETA_CONSULTAS = CARPETA_PROYECTO / "inbox"
CARPETA_RESULTADOS = CARPETA_PROYECTO / "resultados"

# Ruta utilizada por n8n para recibir solicitudes mediante un Webhook
WEBHOOK_URL = "http://localhost:5678/webhook/consultas"

# Tamaño del bloque (cantidad de preguntas por bloque)
TAMANO_BLOQUE = 10

# Funcion para guardar los resultdos que devuelve n8n
# Recibe 2 parametros, la información a guarda y; la ruta y nombre del archivo donde se gardarán
def guardar_json(datos, archivo):

    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(
            datos,
            f,
            ensure_ascii=False,
            indent=4
        )


def main():

    # Lee todas las consultas desde los archivos TXT
    queries = read_queries(str(CARPETA_CONSULTAS))

    if not queries:
        print("No se encontraron consultas.")
        return

    total_queries = len(queries)

    print(f"Total de consultas: {total_queries}")

    # Crea la carpeta de resultados si no existe
    CARPETA_RESULTADOS.mkdir(parents=True, exist_ok=True)

    # Crea el cliente de comunicación con n8n
    client = n8nClient(WEBHOOK_URL)

    # Divide las consultas en bloques - ceiling division, redondeo hacia arriba
    total_bloques = (
        total_queries + TAMANO_BLOQUE - 1
    ) // TAMANO_BLOQUE

    # lista donde se guardan todos los resultados
    resultados_completos = []

    for inicio in range(0, total_queries, TAMANO_BLOQUE):

        # Calcula el nro de lote ej: 0 // 10 + 1 = 1
        lote = inicio // TAMANO_BLOQUE + 1

        # Obtiene las consultas correspondientes al bloque - Ej: de 0 a 10
        #Se guardan en la lista bloque
        bloque = queries[inicio:inicio + TAMANO_BLOQUE]

        # Prepara los datos para enviar a n8n, se guardan en un diccionario
        datos = {
            "lote": lote,
            "total_consultas": total_queries,
            "consultas": bloque
        }

        # Muestra el avance, permite dar seguimiento de los bloques enviados
        print(f"\nEnviando bloque {lote} de {total_bloques}")

        try:

            # Envia el diccinario "datos" a n8n y recibe la respuesta
            resultado = client.enviar_lote(datos)

            # Guarda el resultado individual del lote
            # La expresión se utiliza :03d para representar un nro entero de 3 digitos
            # se completan con 0 a la izquierda - Ej: lote_001.json
            archivo_lote = CARPETA_RESULTADOS / f"lote_{lote:03d}.json"

            # Se llama a la funcion guardar_json para guardar el resultado
            guardar_json(resultado, archivo_lote)

            # Se acumulan los resultados
            resultados_completos.extend(resultado["resultados"])

            # Muestra el resumen del lote
            # Total de resueltos
            resueltas = sum(
                1 for r in resultado["resultados"]
                if r["status"] == "resolved"
            )
            # Total que necesitan revision
            revision = sum(
                1 for r in resultado["resultados"]
                if r["status"] == "needs_review"
            )

            # Imprime en pantalla el resumen final
            print(f"Lote {lote} procesado correctamente.")
            print(f"Respuestas resueltas: {resueltas}")
            print(f"Requieren revisión: {revision}")
            print(f"Archivo guardado: {archivo_lote}")

        except Exception as error:

            print(f"Error en el bloque {lote}: {error}")
            print("Se interrumpe el procesamiento.")
            return

    # Guarda todos los resultados en un único archivo
    datos_completos = {
        "total_consultas": total_queries,
        "cantidad_procesada": len(resultados_completos),
        "resultados": resultados_completos
    }

    archivo_completo = (
        CARPETA_RESULTADOS / "resultados_completos.json"
    )

    guardar_json(datos_completos, archivo_completo)

    print("\n--- PROCESAMIENTO FINALIZADO ---")
    print(f"Total de consultas: {total_queries}")
    print(f"Resultados recibidos: {len(resultados_completos)}")
    print(f"Archivo completo: {archivo_completo}")


if __name__ == "__main__":
    main()
