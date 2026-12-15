#!/usr/bin/env python3

"""main del proyecto"""

import json
from pathlib import Path

from reader import read_queries
from http_client import call_n8n


CARPETA_PROYECTO = Path(__file__).resolve().parent.parent

# Carga la configuración del proyecto, config.json
with open(CARPETA_PROYECTO / "config.example.json", "r", encoding="utf-8") as f:
    config = json.load(f)

CARPETA_CONSULTAS = CARPETA_PROYECTO / config["inbox_dir"]
ARCHIVO_RESULTADOS = CARPETA_PROYECTO / config["results_file"]
TAMANO_BLOQUE = config["batch_size"]

# Toma del config.json la ruta del n8n
WEBHOOK_URL = config["webhook_url"]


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

    print(f"Total de consultas leídas: {total_queries}")

    # Crea la carpeta de resultados si no existe
    ARCHIVO_RESULTADOS.parent.mkdir(parents=True, exist_ok=True)

    # Carga los resultados anteriores si el archivo existe
    if ARCHIVO_RESULTADOS.exists():
        with open(ARCHIVO_RESULTADOS, "r", encoding="utf-8") as f:
            datos_anteriores = json.load(f)

        resultados_anteriores = datos_anteriores.get("resultados", [])
    else:
        resultados_anteriores = []

    # Conserva los resultados anteriores identificados por su ID
    resultados_por_id = {
        r["id"]: r
        for r in resultados_anteriores
        if isinstance(r, dict) and "id" in r
    }

    # Identifica las consultas que ya tienen un estado válido
    ids_procesados = {
        id_consulta
        for id_consulta, resultado in resultados_por_id.items()
        if resultado.get("status") in ("resolved", "needs_review")
    }

    # Filtra las consultas que todavía no tienen un resultado válido
    consultas_pendientes = [
        q for q in queries
        if q["id"] not in ids_procesados
    ]

    if not consultas_pendientes:
        print("Todas las consultas ya fueron procesadas.")
        return

    total_pendientes = len(consultas_pendientes)

    print(f"Consultas pendientes de procesar: {total_pendientes}")

    # Divide las consultas en bloques - ceiling division, redondeo hacia arriba
    total_bloques = (
        total_pendientes + TAMANO_BLOQUE - 1
    ) // TAMANO_BLOQUE

    for inicio in range(0, total_pendientes, TAMANO_BLOQUE):

        # Calcula el nro de lote ej: 0 // 10 + 1 = 1
        lote = inicio // TAMANO_BLOQUE + 1

        # Obtiene las consultas correspondientes al bloque - Ej: de 0 a 10
        #Se guardan en la lista bloque
        bloque = consultas_pendientes[inicio:inicio + TAMANO_BLOQUE]

        # Prepara los datos para enviar a n8n, se guardan en un diccionario
        datos = {
            "lote": lote,
            "total_consultas": total_pendientes,
            "consultas": bloque
        }

        # Muestra el avance, permite dar seguimiento de los bloques enviados
        print(f"\nEnviando bloque {lote} de {total_bloques}")

        try:

            # Envia el diccinario "datos" a n8n y recibe la respuesta
            resultado = call_n8n(WEBHOOK_URL, datos)

            nuevos_resultados = resultado["resultados"]

            # Comprueba que cada resultado corresponda a una consulta enviada
            ids_enviados = {q["id"] for q in bloque}
            ids_recibidos = [r["id"] for r in nuevos_resultados]

            # Comprueba que no existan identificadores duplicados
            if len(ids_recibidos) != len(set(ids_recibidos)):
                raise ValueError("n8n devolvió identificadores duplicados.")

            # Comprueba que se hayan recibido todos los identificadores enviados
            if set(ids_recibidos) != ids_enviados:
                raise ValueError("Los resultados recibidos no corresponden a las consultas enviadas.")

            # Se acumulan los resultados
            for r in nuevos_resultados:
                resultados_por_id[r["id"]] = r

            # Guarda todos los resultados recibidos hasta el momento
            datos_completos = {
                "total_consultas": total_queries,
                "cantidad_procesada": len(resultados_por_id),
                "resultados": list(resultados_por_id.values())
            }

            guardar_json(datos_completos, ARCHIVO_RESULTADOS)

            # Muestra el resumen del lote
            # Total de resueltos
            resueltas = sum(
                1 for r in nuevos_resultados
                if r["status"] == "resolved"
            )
            # Total que necesitan revision
            revision = sum(
                1 for r in nuevos_resultados
                if r["status"] == "needs_review"
            )

            # Imprime en pantalla el resumen final
            print(f"Lote {lote} procesado correctamente.")
            print(f"Respuestas resueltas: {resueltas}")
            print(f"Requieren revisión: {revision}")
            print(f"Archivo guardado: {ARCHIVO_RESULTADOS}")

        except Exception as error:

            print(f"Error en el bloque {lote}: {error}")
            print("Se interrumpe el procesamiento.")
            return

    print("\n--- PROCESAMIENTO FINALIZADO ---")
    print(f"Total de consultas leídas: {total_queries}")
    print(f"Consultas procesadas anteriormente o en esta ejecución: {len(resultados_por_id)}")
    print(f"Archivo completo: {ARCHIVO_RESULTADOS}")


if __name__ == "__main__":
    main()
