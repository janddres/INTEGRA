
#!/usr/bin/env python3

"""Funciones para la comunicación con n8n."""

# Biblioteca de Python que permite realizar solicitudes HTTP
import requests


def call_n8n(webhook_url, datos):
    """
    Envía las consultas a n8n y devuelve la respuesta recibida.
    """

    respuesta = requests.post(
        webhook_url,
        json=datos,
        timeout=120
    )

    # Comprueba que la petición HTTP finalizó correctamente.
    respuesta.raise_for_status()

    # Comprueba que exista contenido.
    if not respuesta.text.strip():
        raise ValueError("n8n devolvió una respuesta vacía.")

    # Transforma el JSON recibido en una estructura de Python.
    try:
        resultado = respuesta.json()
    except ValueError:
        raise ValueError("n8n no devolvió un JSON válido.")

    # Comprueba que la respuesta sea un diccionario.
    if not isinstance(resultado, dict):
        raise ValueError("La respuesta de n8n no tiene el formato esperado.")

    # Calcula cuántas consultas estamos enviando a n8n en el bloque actual
    cantidad_enviada = len(datos["consultas"])

    # Comprueba que el número de lote que devuelve n8n sea el mismo que Python le envió
    if resultado.get("lote") != datos["lote"]:
        raise ValueError("El número de lote recibido no coincide.")

    # Comprueba que el total de consultas que informa n8n coincida con el total que Python le indicó al enviarlas
    if resultado.get("total_consultas") != datos["total_consultas"]:
        raise ValueError("El total de consultas recibido no coincide.")

    # Comprueba que n8n haya procesado exactamente la misma cantidad de consultas que Python le envió en el bloque actual.
    if resultado.get("cantidad_procesada") != cantidad_enviada:
        raise ValueError(
            "La cantidad procesada no coincide con la cantidad enviada."
        )

    # Obtiene la lista que contiene los resultados individuales devueltos por n8n.
    resultados = resultado.get("resultados")

    # Comprueba que la variable resultados sea realmente una lista de Python
    if not isinstance(resultados, list):
        raise ValueError("n8n no devolvió una lista de resultados.")

    # Comprueba que cada resultado sea un diccionario
    if not all(isinstance(r, dict) for r in resultados):
        raise ValueError("Uno o más resultados tienen un formato incorrecto.")

    # Comprueba que la lista de resultados recibida de n8n 
    # tenga exactamente tantos elementos como consultas enviamos en el bloque
    if len(resultados) != cantidad_enviada:
        raise ValueError("La cantidad de resultados recibidos es incorrecta.")

    # Comprueba que cada resultado tenga un ID y un estado válido
    for r in resultados:
        if not r.get("id"):
            raise ValueError("Un resultado no tiene identificador.")

        if r.get("status") not in ("resolved", "needs_review"):
            raise ValueError(
                f"Estado no válido para la consulta {r.get('id')}."
            )

    return resultado
