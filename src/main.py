#!/usr/bin/env python3


"""main del proyecto"""

from pathlib import Path
from reader import read_queries
# from reader_yield import read_queries


# Ruta de la carpeta de consultas
BASE_DIR = Path(__file__).resolve().parent
RUTA_CONSULTAS = BASE_DIR.parent / "inbox"
RUTA_KNOWLEDGE = BASE_DIR.parent / "knowledge" /"knowledge_base.md"


""" # Leer consultas
queries = read_queries(RUTA_CONSULTAS)


# Mostrar resultados
print(f"Total de consultas leídas: {len(queries)}")
print("-" * 50)

for query in queries:
    print(f"ID: {query['id']}")
    print(f"Pregunta: {query['consulta']}")
    print("-" * 50)
 """

# Cargar las consultas disponibles
queries = list(read_queries(RUTA_CONSULTAS))

# Cargar la base de conocimiento
knowledge = read_knowledge(RUTA_KNOWLEDGE)

if not queries:
    print("No hay consultas disponibles para procesar.")
    exit()


# Mostrar las consultas disponibles
print("\nCONSULTAS DISPONIBLES")
print("-" * 50)

for i, query in enumerate(queries, start=1):
    print(f"{i}. {query['id']} - {query['consulta']}")

print("-" * 50)


# Solicitar selección
opcion = input("Seleccioná el número de consulta (0 para todas): ")

if not opcion.isdigit():
    print("Opción inválida.")
    exit()

opcion = int(opcion)

if opcion == 0:
    seleccionadas = queries
elif 1 <= opcion <= len(queries):
    seleccionadas = [queries[opcion - 1]]
else:
    print("Número de consulta fuera de rango.")
    exit()


# Procesar consultas seleccionadas
for query in seleccionadas:
    print("\nProcesando consulta...")
    print(f"ID: {query['id']}")
    print(f"Pregunta: {query['consulta']}")
    print("-" * 50)