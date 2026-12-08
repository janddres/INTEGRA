# Diseño de la solución

Borrador inicial para revisar en equipo. Se irá actualizando durante el desarrollo.

## Problema y alcance

El Centro Horizonte recibe consultas sobre cursos, inscripciones, horarios y constancias. El prototipo lee cada consulta desde un archivo `.txt`, la responde con la información de `knowledge/knowledge_base.md` o la deriva a revisión humana, y guarda los resultados para no repetir el trabajo en la siguiente ejecución.

El sistema debe:

- Procesar las consultas de la carpeta `inbox/` cada vez que se ejecuta `processor.py`.
- Clasificar cada consulta y marcarla como `resolved` o `needs_review`, según la política de la especificación técnica.
- Responder solo con datos que estén en la documentación e indicar de qué secciones salen.
- Guardar el estado de cada consulta en un archivo JSON.

No se incluyen, porque la consigna no los pide: interfaz gráfica, envío de correos, bases de datos externas, RAG, embeddings, agentes múltiples ni publicación en internet.

## Recorrido de una consulta

```mermaid
flowchart TD
    A[inbox/consulta_001.txt] --> B[Python lee el archivo<br/>id = consulta_001]
    B --> C{¿Ya está resolved<br/>o needs_review?}
    C -- Sí --> D[Se saltea]
    C -- No --> V{¿La consulta<br/>está vacía?}
    V -- Sí --> N
    V -- No --> E[Python la envía a n8n<br/>con call_n8n]
    E --> F[n8n lee knowledge_base.md]
    F --> G[n8n arma el prompt]
    G --> H[Gemini clasifica y responde]
    H --> I[n8n revisa el formato]
    I --> J[n8n devuelve el JSON]
    J --> L{¿El JSON cumple<br/>el contrato?}
    L -- Sí --> M[Se guarda resolved<br/>o needs_review]
    L -- No --> N[Se guarda error<br/>con el motivo]
    E -- Falla la conexión --> N
    M --> O[(data/state.json)]
    N --> O
```

1. Python lee el archivo. El identificador es el nombre sin la extensión.
2. Si la consulta ya está como `resolved` o `needs_review`, no se vuelve a enviar. Si está vacía, se guarda como `error` sin enviarla.
3. Si es nueva o quedó en `error`, Python la envía a n8n.
4. n8n agrega la documentación, le pide a Gemini la respuesta y revisa el formato.
5. Python controla el JSON recibido y lo guarda. Si algo falla, se guarda `error` con el motivo.

| Componente | Responsabilidad |
|---|---|
| Python (`processor.py`) | Lee la configuración y las consultas, decide cuáles enviar, las envía con `call_n8n`, controla las respuestas y guarda el estado. No usa la clave de Gemini. |
| n8n | Recibe la consulta en el webhook, lee la documentación, consulta a Gemini, revisa el formato y devuelve el resultado. |
| Gemini | Elige la categoría, decide si se responde o se deriva y redacta la respuesta o el motivo usando solo la documentación. No genera el estado `error`. |

## Decisiones

### Estado

| Situación | Estado | Ejemplo |
|---|---|---|
| Todas las partes se responden con la documentación | `resolved` | "¿Cuándo empieza Programación Inicial?" |
| La documentación niega algo de forma explícita | `resolved` | "¿Tienen sede presencial?" |
| La consulta es ambigua | `needs_review` | "¿Cuándo empieza el curso?" (no dice cuál) |
| Falta información | `needs_review` | "¿Cuánto cuesta Herramientas Digitales?" |
| Se pregunta por algo futuro que no está publicado | `needs_review` | "¿Habrá cursos presenciales en verano?" |
| La documentación indica que lo resuelve una persona | `needs_review` | Convenios empresariales |
| El tema no corresponde a la institución | `needs_review` | Trámites migratorios |
| Varias preguntas y una no se puede responder | `needs_review` | Fecha de inicio y opción presencial en verano |
| Falla técnica | `error` | n8n apagado o respuesta inválida |

### Clasificación

### Fundamentación

### Persistencia

### Errores

### Alternativas consideradas

## Organización del trabajo

Integrantes: Nabila, Agostina y Andrés. Las responsabilidades se acuerdan en la reunión del 08/12/2026.

| Actividad | Responsable | Revisa |
|---|---|---|
| Procesador Python | | |
| Workflow de n8n y prompt | | |
| Pruebas | | |
| Diseño y bitácora | Todos | Todos |

Cada integrante trabaja en su propia rama y otro integrante revisa los cambios antes de unirlos a `main`.
