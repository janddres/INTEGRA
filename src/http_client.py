
#!/usr/bin/env python3

"""Funciones para la comunicación con n8n."""

import json
from http.client import HTTPException
from urllib import error, request


class WebhookError(Exception):
    """Fallo técnico del Webhook o respuesta que no contiene un objeto JSON."""


def call_n8n(webhook_url, datos, timeout=120):
    """
    Envía las consultas a n8n y devuelve la respuesta recibida.
    """

    # Calcula cuántas consultas estamos enviando a n8n en el bloque actual
    cantidad_enviada = len(datos["consultas"])

    # Convierte los datos a formato JSON para enviarlos mediante HTTP
    data = json.dumps(datos, ensure_ascii=False).encode("utf-8")

    req = request.Request(
        webhook_url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        method="POST",
    )

    # Intenta establecer la comunicación con n8n
    try:
        with request.urlopen(req, timeout=timeout) as response:
            body = response.read().decode("utf-8")

    except error.HTTPError as exc:
        status = exc.code
        exc.close()
        raise WebhookError(f"El Webhook devolvió HTTP {status}") from exc

    except (error.URLError, OSError, UnicodeError, HTTPException) as exc:
        raise WebhookError(
            f"No se pudo leer la respuesta del Webhook: {exc}"
        ) from exc

    # Transforma el JSON recibido en una estructura de Python
    try:
        resultado = json.loads(body)
    except json.JSONDecodeError as exc:
        raise WebhookError("El Webhook devolvió JSON inválido") from exc

    # Comprueba que la respuesta sea un diccionario
    if not isinstance(resultado, dict):
        raise WebhookError("La respuesta del Webhook no tiene el formato esperado.")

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
