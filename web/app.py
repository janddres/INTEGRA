#!/usr/bin/env python3
# comentario
"""Aplicación web para visualizar los resultados del proyecto SIGC."""

import json
from pathlib import Path
from flask import Flask, render_template, request

# Se determina la carpeta raíz del proyecto.
BASE_DIR = Path(__file__).resolve().parent.parent

# Se definen las rutas de los archivos.
RUTA_RESULTADOS = BASE_DIR / "resultados" / "resultados_completos.json"
RUTA_INBOX = BASE_DIR / "inbox"

# Creacion de la aplicación Flask.
app = Flask(__name__)

# Función para recuperar los resultados del archivo JSON.
def cargar_resultados():

    if not RUTA_RESULTADOS.exists():
        raise FileNotFoundError(
            f"No se encontró el archivo: {RUTA_RESULTADOS}"
        )

    with RUTA_RESULTADOS.open("r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    return datos


# Función para recuperar el texto original de cada consulta.
def obtener_consulta(identificador):

    archivo = RUTA_INBOX / f"{identificador}.txt"

    if archivo.exists():
        return archivo.read_text(encoding="utf-8").strip()

    return "Consulta original no encontrada."


# Ruta principal de la aplicación.
@app.route("/")
def inicio():

    try:
        datos = cargar_resultados()

        # Recuperamos todos los resultados originales.
        todos_resultados = datos.get("resultados", [])

        # Adaptamos los resultados al formato de lista utilizado por la interfaz.
        if isinstance(todos_resultados, dict):
            todos_resultados = list(todos_resultados.values())
        elif not isinstance(todos_resultados, list):
            raise ValueError("El campo 'resultados' no contiene una lista ni un diccionario.")

        # Recuperamos el texto original de cada consulta.
        consultas = {
            r.get("id", ""): obtener_consulta(r.get("id", ""))
            for r in todos_resultados
        }

        # Calculamos las estadísticas generales.
        total = datos.get("total_consultas", len(todos_resultados))

        resueltos = sum(
            1 for r in todos_resultados
            if r.get("status") == "resolved"
        )

        revision = sum(
            1 for r in todos_resultados
            if r.get("status") == "needs_review"
        )

        errores = sum(
            1 for r in todos_resultados
            if r.get("status") == "error"
        )

        # Recuperacion los filtros seleccionados por el usuario.
        busqueda = request.args.get("busqueda", "").strip()
        estado = request.args.get("estado", "todos")
        orden = request.args.get("orden", "revision")

        # Creamos una copia para aplicar los filtros.
        resultados = list(todos_resultados)

        # Se filtran los resultados según el estado seleccionado.
        if estado in ("resolved", "needs_review", "error"):
            resultados = [
                r for r in resultados
                if r.get("status") == estado
            ]

        # Se filtran por texto en los campos seleccionados.
        if busqueda:
            termino = busqueda.casefold()

            resultados = [
                r for r in resultados
                if termino in r.get("id", "").casefold()
                or termino in consultas.get(r.get("id", ""), "").casefold()
                or termino in (r.get("category") or "").casefold()
                or termino in (r.get("answer") or "").casefold()
                or termino in (r.get("reason") or "").casefold()
            ]

        # Se ordenan los resultados.
        if orden == "revision":
            resultados.sort(
                key=lambda r: (
                    0 if r.get("status") == "needs_review"
                    else 1 if r.get("status") == "error"
                    else 2,
                    r.get("id", "")
                )
            )

        elif orden == "id":
            resultados.sort(
                key=lambda r: r.get("id", "")
            )

        elif orden == "category":
            resultados.sort(
                key=lambda r: (
                    r.get("category", ""),
                    r.get("id", "")
                )
            )

        return render_template(
            "index.html",
            resultados=resultados,
            consultas=consultas,
            total=total,
            resueltos=resueltos,
            revision=revision,
            errores=errores,
            busqueda=busqueda,
            estado=estado,
            orden=orden
        )

    except FileNotFoundError:
        return render_template(
            "error.html",
            titulo="Todavía no hay resultados disponibles",
            mensaje="Aún no se han procesado consultas. Cuando se ejecute el procesamiento, los resultados aparecerán aquí."
        )

    except (json.JSONDecodeError, ValueError):
        return render_template(
            "error.html",
            titulo="No se pudieron cargar los resultados",
            mensaje="El archivo de resultados presenta un problema de formato. Contactá al administrador del sistema."
        ), 500


# Punto de entrada de la aplicación.
if __name__ == "__main__":
    app.run(debug=True)
