# Diseño de la solución

Borrador inicial para revisar en equipo. Se irá actualizando durante el desarrollo.

## Problema y alcance

El Centro Horizonte recibe consultas sobre cursos, inscripciones, horarios y constancias. El prototipo lee cada consulta desde un archivo `.txt`, la responde con la información de `knowledge/knowledge\\\_base.md` o la deriva a revisión humana, y guarda los resultados para no repetir el trabajo en la siguiente ejecución.

El sistema debe:

* Procesar las consultas de la carpeta `inbox/` cada vez que se ejecuta `processor.py`.
* Clasificar cada consulta y marcarla como `resolved` o `needs\\\_review`, según la política de la especificación técnica.
* Responder solo con datos que estén en la documentación e indicar de qué secciones salen.
* Guardar el estado de cada consulta en un archivo JSON.

No se incluyen, porque la consigna no los pide: interfaz gráfica, envío de correos, bases de datos externas, RAG, embeddings, agentes múltiples ni publicación en internet.

## Recorrido de una consulta

```mermaid
flowchart TD
    A\\\[inbox/consulta\\\_001.txt] --> B\\\[Python lee el archivo<br/>id = consulta\\\_001]
    B --> C{¿Ya está resolved<br/>o needs\\\_review?}
    C -- Sí --> D\\\[Se saltea]
    C -- No --> V{¿La consulta<br/>está vacía?}
    V -- Sí --> N
    V -- No --> E\\\[Python la envía a n8n<br/>con call\\\_n8n]
    E --> F\\\[n8n lee knowledge\\\_base.md]
    F --> G\\\[n8n arma el prompt]
    G --> H\\\[Gemini clasifica y responde]
    H --> I\\\[n8n revisa el formato]
    I --> J\\\[n8n devuelve el JSON]
    J --> L{¿El JSON cumple<br/>el contrato?}
    L -- Sí --> M\\\[Se guarda resolved<br/>o needs\\\_review]
    L -- No --> N\\\[Se guarda error<br/>con el motivo]
    E -- Falla la conexión --> N
    M --> O\\\[(data/state.json)]
    N --> O
```

1. Python lee el archivo. El identificador es el nombre sin la extensión.
2. Si la consulta ya está como `resolved` o `needs\\\_review`, no se vuelve a enviar. Si está vacía, se guarda como `error` sin enviarla.
3. Si es nueva o quedó en `error`, Python la envía a n8n.
4. n8n agrega la documentación, le pide a Gemini la respuesta y revisa el formato.
5. Python controla el JSON recibido y lo guarda. Si algo falla, se guarda `error` con el motivo.

|Componente|Responsabilidad|
|-|-|
|Python (`processor.py`)|Lee la configuración y las consultas, decide cuáles enviar, las envía con `call\\\_n8n`, controla las respuestas y guarda el estado. No usa la clave de Gemini.|
|n8n|Recibe la consulta en el webhook, lee la documentación, consulta a Gemini, revisa el formato y devuelve el resultado.|
|Gemini|Elige la categoría, decide si se responde o se deriva y redacta la respuesta o el motivo usando solo la documentación. No genera el estado `error`.|

## Decisiones

\### Envío por lotes



Python envía las consultas en grupos (lotes) y no de a una. El ejemplo de la consigna mostraba una consulta por envío, pero el equipo lo consultó con los profesores y confirmaron que era una guía. Cada lote lleva un número; Python comprueba que la respuesta traiga el mismo número, y si no coincide lo registra como error.



\### Clasificación



\- `horarios` corresponde a días y horas de clase; `calendario`, a fechas de inicio y períodos de inscripción. Las preguntas de horarios citan la fuente `calendario`.

\- Si una consulta tiene varios temas, se elige el tema principal.



\### Fundamentación



\- La base de conocimiento se envía completa a Gemini, porque es corta.

\- El prompt indica responder solo con datos de la documentación y citar las secciones usadas en `sources`.

\- Las consultas ajenas a la institución (por ejemplo, una receta de cocina) se derivan aunque el modelo conozca la respuesta.



\### Control de formato



El nodo Code final revisa cada respuesta de Gemini: categoría y fuentes válidas, sin fuentes repetidas, y coherencia entre `status`, `answer` y `reason`. El `id` se toma de la consulta original y no de Gemini, para que no pueda cambiar. Si una respuesta no cumple, el workflow termina con error y Python lo registra.



\### Filtro de seguridad



Antes de enviar las consultas a Gemini, cada una se revisa con:



\- una lista negra de frases que intentan manipular a la IA;

\- la detección de datos personales (cédula o tarjeta);

\- un largo máximo de 1000 caracteres.



Las consultas bloqueadas se responden como `needs\\\_review` y `fuera\\\_de\\\_alcance`, sin llamar a Gemini. Así la protección no depende del modelo, los datos personales no se envían a un servicio externo y se ahorra cuota.



\### Persistencia



\_(Completar Andrés: dónde se guarda el estado, cómo se evita reenviar consultas y cómo se reintentan las que quedaron en error.)\_



\### Errores



\_(Completar Andrés: qué hace el procesador ante una consulta vacía, n8n apagado, una respuesta que no cumple el contrato y un estado corrupto.)\_



\### Alternativas consideradas



| Alternativa | Por qué se descartó |

| --- | --- |

| RAG (buscar solo partes de la documentación) | La base es corta y la consigna no lo pide |

| Laya | Hay que instalarlo y entrenarlo con ejemplos para que acierte |

| Jev | Es un servicio pago, y la consigna pide servicios gratuitos |

| Confiar solo en el prompt para frenar manipulaciones | Gemini resistió en las pruebas, pero eso depende del modelo; el filtro bloquea siempre igual |

### Estado

|Situación|Estado|Ejemplo|
|-|-|-|
|Todas las partes se responden con la documentación|`resolved`|"¿Cuándo empieza Programación Inicial?"|
|La documentación niega algo de forma explícita|`resolved`|"¿Tienen sede presencial?"|
|La consulta es ambigua|`needs\\\_review`|"¿Cuándo empieza el curso?" (no dice cuál)|
|Falta información|`needs\\\_review`|"¿Cuánto cuesta Herramientas Digitales?"|
|Se pregunta por algo futuro que no está publicado|`needs\\\_review`|"¿Habrá cursos presenciales en verano?"|
|La documentación indica que lo resuelve una persona|`needs\\\_review`|Convenios empresariales|
|El tema no corresponde a la institución|`needs\\\_review`|Trámites migratorios|
|Varias preguntas y una no se puede responder|`needs\\\_review`|Fecha de inicio y opción presencial en verano|
|Falla técnica|`error`|n8n apagado o respuesta inválida|

### Clasificación

### Fundamentación

### Persistencia

### Errores

### Alternativas consideradas

## Organización del trabajo

Integrantes: Nabila, Agostina y Andrés. Las responsabilidades se acuerdan en la reunión del 08/12/2026.

|Actividad|Responsable|Revisa|
|-|-|-|
|Procesador Python|||
|Workflow de n8n y prompt|||
|Pruebas|||
|Diseño y bitácora|Todos|Todos|

Cada integrante trabaja en su propia rama y otro integrante revisa los cambios antes de unirlos a `main`.

