#!/usr/bin/env python3

# Biblioteca de Python que permite realizar solicitudes HTTP
import requests


class n8nClient:

    def __init__(self, webhook_url):
        self.webhook_url = webhook_url

    # Metodo para enviar el lote y recibir respuesta
    # Recibe como parametro el diccionario que construimos en el main
    def enviar_lote(self, datos):

        respuesta = requests.post(
            self.webhook_url,
            json=datos,
            timeout=120
        )

        # Imprime en pantalla la respuesta de n8n, la respuesta es de tipo response.
        print("\n--- RESPUESTA DE N8N ---")
        print("Código HTTP:", respuesta.status_code)
        print("Content-Type:", respuesta.headers.get("Content-Type"))
        print("Contenido recibido:", repr(respuesta.text))
        print("------------------------\n")

        # Comprobar que la peticion Http finalizó correctamente.
        respuesta.raise_for_status()

        # Comprobar que exista contenido
        # La respuesta.text es la que recibimos de n8n
        # strip() elimina espacios en blanco al inio y fin de la cadena
        if not respuesta.text.strip():
            raise ValueError("n8n devolvió una respuesta vacía.")

        # Transformar el contenido JSON recibido en una estructura que Python
        try:
            resultado = respuesta.json()
        except ValueError:
            raise ValueError("n8n no devolvió un JSON válido.")

        # Comprueba que el resultado obtenido al convertir el JSON sea realmente un diccionario de Python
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

        # Comprueba que la lista de resultados recibida de n8n 
        # tenga exactamente tantos elementos como consultas enviamos en el bloque
        if len(resultados) != cantidad_enviada:
            raise ValueError("La cantidad de resultados recibidos es incorrecta.")

        return resultado
