#!/usr/bin/env python3


"""main del proyecto"""
import json
from pathlib import Path
from reader import read_queries

# Ruta de la carpeta de consultas
BASE_DIR = Path(__file__).resolve().parent
RUTA_CONSULTAS = BASE_DIR.parent / "inbox"
RUTA_KNOWLEDGE = BASE_DIR.parent / "knowledge" /"knowledge_base.md"


# Leer consultas
queries = read_queries(RUTA_CONSULTAS)


# Mostrar resultados
print(f"Total de consultas leídas: {len(queries)}")

""" print("-" * 50)

for query in queries:
    print(f"ID: {query['id']}")
    print(f"Pregunta: {query['question']}")
    print("-" * 50) """

# Convertir las consultas a JSON
queries_json = json.dumps(
    queries,
    ensure_ascii=False,
    indent=4
)

# print(queries_json)

# Guardar las consultas en un archivo JSON
RUTA_JSON = BASE_DIR.parent / "to_n8n" / "queries.json"

with open(RUTA_JSON, "w", encoding="utf-8") as file:
    json.dump(
        queries,
        file,
        ensure_ascii=False,
        indent=4
    )

print(f"Archivo JSON generado correctamente: {RUTA_JSON}")