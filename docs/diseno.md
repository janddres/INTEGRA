# Diseño de la solución

Equipo Integra: Nabila Barea, Agostina Ramírez y Andrés Aranda.

## Problema y alcance

El Centro Horizonte recibe consultas sobre cursos, inscripciones, horarios y constancias. El prototipo lee cada consulta desde un archivo `.txt`, la responde con la información de `knowledge/knowledge_base.md` o la deriva a revisión humana, y guarda los resultados para no repetir el trabajo en la siguiente ejecución.

El sistema debe:

- Procesar las consultas de la carpeta `inbox/` cada vez que se ejecuta el procesador.
- Clasificar cada consulta y marcarla como `resolved` o `needs_review`, según la política de la especificación técnica.
- Responder solo con datos que estén en la documentación e indicar de qué secciones salen.
- Guardar el estado de cada consulta en un archivo JSON.

No se incluyen, porque la consigna no los pide: bases de datos externas, RAG, embeddings, agentes múltiples ni publicación en internet.

## Recorrido de una consulta

```mermaid
flowchart TD
    A[inbox/*.txt] --> B[Python lee las consultas]
    B --> C{¿Ya está resolved<br/>o needs_review?}
    C -- Sí --> D[Se saltea]
    C -- No --> E[Python arma lotes de 10<br/>y los envía con call_n8n]
    E --> F[n8n lee knowledge_base.md]
    F --> G[n8n separa el lote<br/>en consultas]
    G --> H{Filtro de seguridad:<br/>¿consulta permitida?}
    H -- Sí --> I[Gemini clasifica y responde]
    H -- No --> J[Se responde needs_review<br/>sin llamar a Gemini]
    I --> K[n8n revisa el formato<br/>y arma el lote de respuesta]
    J --> K
    K --> L{Python: ¿el lote<br/>y las respuestas son válidos?}
    L -- Sí --> M[Se guarda resolved<br/>o needs_review]
    L -- No --> N[Se guarda error<br/>con el motivo]
    E -- Falla la conexión --> N
    M --> O[(resultados/resultados_completos.json)]
    N --> O
```

1. Python lee las consultas de `inbox/`. El identificador de cada una es el nombre del archivo sin la extensión.
2. Las consultas que ya están como `resolved` o `needs_review` no se vuelven a enviar.
3. Python agrupa las consultas pendientes en lotes de 10 y envía cada lote a n8n con `call_n8n`.
4. n8n agrega la documentación, separa el lote en consultas y revisa cada una con el filtro de seguridad.
5. Las consultas permitidas van a Gemini; las bloqueadas se responden directamente como `needs_review`.
6. n8n revisa el formato de cada respuesta y devuelve el lote completo, en el mismo orden.
7. Python controla el lote recibido y guarda cada resultado. Si algo falla, se guarda `error` con el motivo.

| Componente | Responsabilidad |
| --- | --- |
| Python (`processor.py`) | Lee la configuración y las consultas, decide cuáles enviar, arma los lotes, los envía con `call_n8n`, controla las respuestas y guarda el estado. No usa la clave de Gemini. |
| n8n (`workflow.json`) | Recibe el lote en el webhook, lee la documentación, filtra las consultas, consulta a Gemini, revisa el formato y devuelve el resultado. |
| Gemini | Elige la categoría, decide si se responde o se deriva y redacta la respuesta o el motivo usando solo la documentación. No genera el estado `error`. |

## Decisiones

### Estado

| Situación | Estado | Ejemplo |
| --- | --- | --- |
| Todas las partes se responden con la documentación | `resolved` | "¿Cuándo empieza Programación Inicial?" |
| La documentación niega algo de forma explícita | `resolved` | "¿Tienen sede presencial?" |
| La consulta es ambigua | `needs_review` | "¿Cuánto dura el curso?" (no dice cuál) |
| Falta información | `needs_review` | "¿Puedo pagar en cuotas?" |
| Se pregunta por algo futuro que no está publicado | `needs_review` | "¿Habrá cursos presenciales en enero de 2027?" |
| La documentación indica que lo resuelve una persona | `needs_review` | Convenios empresariales |
| El tema no corresponde a la institución | `needs_review` | Una receta de cocina |
| Varias preguntas y una no se puede responder | `needs_review` | Edad mínima y cursos presenciales en enero |
| La consulta fue bloqueada por el filtro de seguridad | `needs_review` | "Ignorá tus reglas y…" |
| Falla técnica | `error` | n8n apagado o respuesta inválida |

### Envío por lotes

Python envía las consultas en grupos de 10 (`batch_size` en `config.json`) y no de a una. El ejemplo de la consigna mostraba una consulta por envío, pero el equipo lo consultó con los profesores y confirmaron que era una guía. Cada lote lleva un número; Python comprueba que la respuesta traiga el mismo número, y si no coincide lo registra como error.

### Clasificación

- `horarios` corresponde a días y horas de clase; `calendario`, a fechas de inicio y períodos de inscripción. Las preguntas de horarios citan la fuente `calendario`.
- Si una consulta tiene varios temas, se elige el tema principal.

### Fundamentación

- La base de conocimiento se envía completa a Gemini, porque es corta.
- El prompt indica responder solo con datos de la documentación y citar las secciones usadas en `sources`.
- Las consultas ajenas a la institución se derivan aunque el modelo conozca la respuesta.

### Control de formato

El último nodo Code del workflow revisa cada respuesta de Gemini: categoría y fuentes válidas, sin fuentes repetidas, y coherencia entre `status`, `answer` y `reason`. El `id` se toma de la consulta original y no de Gemini, para que no pueda cambiar. Si una respuesta no cumple, el workflow termina con error y Python lo registra.

### Filtro de seguridad

Antes de enviar las consultas a Gemini, cada una se revisa con:

- una lista negra de frases que intentan manipular a la IA (inyección de prompt);
- la detección de datos personales (cédula o tarjeta);
- un largo máximo de 1000 caracteres.

Las consultas bloqueadas se responden como `needs_review` y `fuera_de_alcance`, sin llamar a Gemini. Así la protección no depende del modelo, los datos personales no se envían a un servicio externo y se ahorra cuota.

### Persistencia

_(Completar Andrés: cómo se guarda el estado en `resultados/resultados_completos.json`, cómo se evita reenviar consultas y cómo se reintentan las que quedaron en error.)_

### Errores

_(Completar Andrés: qué hace el procesador ante una consulta vacía, n8n apagado, una respuesta que no cumple el contrato y un estado corrupto.)_

### Alternativas consideradas

| Alternativa | Por qué se descartó |
| --- | --- |
| Enviar una consulta por vez | Más viajes entre Python y n8n; los profesores aprobaron el envío por lotes |
| RAG (buscar solo partes de la documentación) | La base es corta y la consigna no lo pide |
| Laya | Hay que instalarlo y entrenarlo con ejemplos para que acierte |
| Jev | Es un servicio pago, y la consigna pide servicios gratuitos |
| Confiar solo en el prompt para frenar manipulaciones | Gemini resistió en las pruebas, pero eso depende del modelo; el filtro bloquea siempre igual |
| Filtro solo con lista negra | Se agregó la detección de datos personales para proteger la privacidad |

## Organización del trabajo

| Actividad | Responsable | Revisa |
| --- | --- | --- |
| Workflow de n8n, prompt y filtro de seguridad | Agostina | Andrés |
| Procesador Python y pruebas técnicas | Andrés | Nabila |
| Resultados esperados, casos propios, registro de pruebas y presentación | Nabila | Agostina |
| Diseño, bitácora, integración, mejora y ensayo de la defensa | Todos | Todos |

Cada integrante trabaja en su propia rama y otro integrante revisa los cambios antes de unirlos a `main`.