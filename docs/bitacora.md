# Bitácora del equipo "INTEGRA"

## Integrantes y acuerdos

Integrantes: Nabila Barea, Agostina Ramírez y Andrés Aranda.

Responsabilidades (acordadas el 08/12/2026):
- Agostina: workflow de n8n y prompt de Gemini. La revisa Andrés.
- Andrés: procesador Python y pruebas técnicas. Lo revisa Nabila.
- Nabila: resultados esperados, casos propios, registro de pruebas y presentación. La revisa Agostina.
- Todos: bitácora, diseño, integración, mejora y ensayo de la defensa.

Revisión entre pares: cada integrante trabaja en su propia rama y otro integrante revisa los cambios antes de unirlos a main.

## Registro de trabajo

- **Fecha y participantes**: 01/12/2026 - Nabila, Agostina y Andrés
- **Propósito de la sesión**: Primer encuentro y coordinación del trabajo inicial. No se asignan responsabilidades; se acordarán en los días siguientes.
- **Cambios realizados y evidencia asociada**: No se realizaron cambios en esta reunión.
- **Decisiones y motivos**: Se decide leer la documentación para comprender el proyecto. También se acuerda tener primero el proyecto básico funcionando y, a partir de ahí, avanzar con posibles mejoras, para llegar al menos con lo mínimo necesario resuelto. Se decide usar las plantillas proporcionadas en el curso para ordenar la documentación. Acordamos tener en cuenta la charla de la clase anterior sobre la IA y su uso ético.
- **Dificultades y cómo se investigaron**: No se identifican dificultades graves. Solo la alta carga horaria laboral de los integrantes, que se resuelve armando un pequeño calendario con los horarios disponibles de cada uno.
- **Uso de IA o ayuda externa y cómo se verificó**: No se utilizó IA en esta reunión.
- **Material generado que se corrigió o descartó y motivo**: Ninguno.
- **Próximos pasos y responsables**: Generar una división del trabajo. Comprobar que tenemos los requisitos técnicos para correr la solución, según la guía de los docentes.
- **Temas tratados**: Días y horarios disponibles de los integrantes del equipo.
- **Tareas realizadas**: Se creó el repositorio en GitHub y se agregaron los colaboradores. Se creó un Gmail compartido para usar n8n, aunque luego se use de forma local.

---

- **Fecha y participantes**: 07/12/2026 - Nabila, Andrés y Agostina (comunicación por el grupo de WhatsApp)
- **Propósito de la sesión**: Conocer el estado de avance antes de la clase del día siguiente.
- **Tareas realizadas**:
    - Andrés: con la cuenta compartida del grupo creó un tablero de Trello con algunas tareas iniciales.
    - Nabila: reunió datos básicos de cada integrante y consultó el nombre del proyecto para la presentación que empezó en Canva, también con la cuenta del grupo.
    - Agostina: imprimió una posible división de tareas hecha con ayuda de Claude (IA) y armó unos primeros visuales de apoyo con NAPKIN, herramienta de IA vista en el curso.
- **Decisiones y motivos**: El proyecto se llama SIGC. El grupo se llama INTEGRA porque es fácil de pronunciar, corto y hace alusión a la solución, que integra varias herramientas.

---

- **Fecha y participantes**: 08/12/2026 - Nabila, Agostina y Andrés
- **Propósito de la sesión**: Segundo encuentro, distribución de tareas y comienzo de las que se puedan.
- **Cambios realizados y evidencia asociada**:
    - Andrés: código inicial del procesador y bitácora ([68738a0](https://github.com/janddres/SIGC/commit/68738a0), [6b23a00](https://github.com/janddres/SIGC/commit/6b23a00)), separación de sesiones en la bitácora ([645f7a8](https://github.com/janddres/SIGC/commit/645f7a8)), reorganización de objetos Python ([5751a57](https://github.com/janddres/SIGC/commit/5751a57)), consultas adicionales en inbox ([1722c9c](https://github.com/janddres/SIGC/commit/1722c9c)) y unión de su rama a main ([0394bfa](https://github.com/janddres/SIGC/commit/0394bfa)).
    - Agostina: documentación inicial, diseño y bitácora ([d765fb7](https://github.com/janddres/SIGC/commit/d765fb7)).
    - Nabila: comenzó a completar la tabla de registro de pruebas con nuevas preguntas, identificadores y resultados esperados. Lo hizo primero en su repositorio personal y luego lo pasó al repositorio grupal ([538eb67](https://github.com/Nabila-Barea/SIGC/commit/538eb675c7a7d60d0e6d931856d0f37721c32e41)).
- **Decisiones y motivos**: Se distribuyen las actividades así:
    - Agostina: workflow de n8n y prompt de Gemini. Revisa: Andrés.
    - Andrés: procesador Python y pruebas técnicas. Revisa: Nabila.
    - Nabila: resultados esperados de las consultas, casos propios, registro en docs y presentación. Revisa: Agostina.
    - Todos: bitácora, diseño, integración, mejora y ensayo de la defensa.

    Cada uno se sintió cómodo con lo que le tocó, por eso la división se aceptó por unanimidad.
- **Dificultades y cómo se investigaron**: No se identifican dificultades en esta reunión.
- **Uso de IA o ayuda externa y cómo se verificó**: Se usó Claude (IA) para preparar una propuesta de reparto de tareas y un plan de trabajo por días. La propuesta se revisó y ajustó en equipo durante la clase antes de aceptarla.
- **Material generado que se corrigió o descartó y motivo**: Se descartaron dos de los primeros archivos Python: `src/reader_yield.py`, porque enviaba preguntas con interacción del usuario, y `src/knowledgebase.py`, porque leía la base de conocimiento y no era necesario: esa lectura la hace n8n.
- **Próximos pasos y responsables**: Los definidos en decisiones.
- **Temas tratados**: Distribución y metodología del trabajo, disponibilidad horaria, análisis del bosquejo del flujo de la solución y de los estados esperados en los casos de prueba.
- **Tareas realizadas**: Comienzo del workflow de n8n, actualización de esta bitácora y comienzo de los resultados esperados de las consultas de inbox. Se acuerda que cada integrante sea responsable principal de su tarea, para evitar conflictos al menos al comienzo.
- **Alternativas evaluadas**: Los profesores señalaron posibles inconvenientes de un flujo lineal en el que un modelo generativo (Gemini) clasifica y redacta a la vez. Sugirieron evaluar modelos de decisión como Laya (código abierto, se ejecuta localmente) o Jev (servicio de TypeSafe AI), que devuelven una opción de una lista o un sí/no en lugar de texto, y que podrían usarse para clasificar o derivar las consultas antes de llamar a Gemini. Lo consideraron más importante que recibir las consultas desde otro lugar, como el correo electrónico. El equipo decidió no incorporarlos por ahora, para priorizar la solución básica funcionando.

---

### 09/12 al 11/12 - Avance individual en las tareas asignadas

- **Fecha y participantes**: 09/12/2026 al 10/12/2026 - Agostina
- **Propósito de la sesión**: Armar, probar y publicar el workflow de n8n.
- **Cambios realizados y evidencia asociada**: Workflow terminado y publicado: Webhook → lectura de la base de conocimiento → Gemini → control del formato → respuesta. Exportado como workflow.json en la rama Agos. Evidencia: commit [99d23d0](https://github.com/janddres/SIGC/commit/99d23d0) (workflow) y commit [1691e43](https://github.com/janddres/SIGC/commit/1691e43) (bitácora).
- **Decisiones y motivos**:
    - La base de conocimiento se envía completa a Gemini porque es corta.
    - El nodo Code revisa que la respuesta cumpla el contrato; si no cumple, da error.
- **Dificultades y cómo se investigaron**:
    - "Execute step" del Basic LLM Chain no mostraba resultado ni quedaba registrado en Executions. Se resolvió ejecutando el workflow completo con una consulta enviada desde PowerShell.
    - Chrome traducía la página de n8n y mostraba "cuerpo" y "pregunta" en lugar de body y question. Se desactivó la traducción.
- **Uso de IA o ayuda externa y cómo se verificó**: Se usó Claude como guía para configurar los nodos, el prompt y el código. Se verificó probando consultas y comparando las respuestas con la base de conocimiento.
- **Material generado que se corrigió o descartó y motivo**: La consulta "¿Va a haber cursos presenciales en verano?" dio resolved cuando debía dar needs_review. Se deja como caso para la mejora.
- **Próximos pasos y responsables**: Andrés integra el workflow con Python. Pasar el caso fallido a Nabila.

- **Fecha y participantes**: 09/12/2026 al 11/12/2026 - Nabila
- **Propósito de la sesión**: Avance en las pruebas.
- **Cambios realizados y evidencia asociada**: Preparé los casos de prueba iniciales y organicé las consultas adicionales, de consulta_013 a consulta_024, para nuevas pruebas. También colaboré con el registro y la revisión de los resultados: 8 consultas quedaron en resolved y 4 en needs_review. Evidencia: commit [d2f3a97](https://github.com/janddres/SIGC/commit/d2f3a977a847446d58b715988e88ace52d513980).
- **Dificultades y cómo se investigaron**: En las primeras pruebas se detectó que las consultas ya procesadas volvían a enviarse al ejecutar otra vez el procesador. Se le comunicó a Andrés para revisar la persistencia de los estados, y luego se agregaron validaciones para evitar el reenvío.
- **Respuestas no fundamentadas**: Se tuvo en cuenta que las respuestas deben basarse en knowledge/knowledge_base.md, sin inventar datos cuando la documentación no alcanza.
- **Decisiones de derivación**: Se derivan a revisión humana las consultas que no se pueden responder con seguridad usando la base de conocimiento. En las pruebas iniciales esto pasó en los casos 009, 010, 011 y 012.
- **Uso de IA o ayuda externa y cómo se verificó**: Usé IA como apoyo para organizar las consultas de prueba, revisar los resultados y mejorar la redacción. Lo verifiqué comparando las respuestas con la base de conocimiento y los resultados del procesador.
- **Material generado que se corrigió o descartó y motivo**: El problema de persistencia mencionado arriba, informado a Andrés para su revisión.
- **Próximos pasos y responsables**: Continuar con las pruebas adicionales y actualizar el registro de resultados.

- **Fecha y participantes**: 09/12/2026 al 11/12/2026 - Andrés
- **Propósito de la sesión**: Cambios en el procesador.
- **Cambios realizados y evidencia asociada**: Cambio en la estructura: se incorpora config.json, main pasa a llamarse processor y n8nClient pasa a http_client. Se agregan validaciones para no volver a enviar preguntas ya respondidas.
- **Decisiones y motivos**: Se integra config.json para que la configuración no quede dentro del código y sea más fácil de cambiar. Los otros cambios siguen la consigna del proyecto.
- **Dificultades y cómo se investigaron**: Las consultas ya procesadas volvían a enviarse al ejecutar otra vez el procesador. Se agregaron validaciones para evitar el reenvío de consultas ya respondidas.
- **Uso de IA o ayuda externa y cómo se verificó**: Se consultó a la IA qué otros elementos incorporar a config.json; se agregó el tamaño del lote de preguntas.
- **Material generado que se corrigió o descartó y motivo**: Se generó config.json y se corrigieron processor y http_client.
- **Próximos pasos y responsables**: Verificar el funcionamiento y analizar mejoras.

---

- **Fecha y participantes**: 11/12/2026 - Nabila, Andrés y Agostina
- **Propósito de la sesión**: Poner en común los avances individuales, comprobar el flujo funcionando, analizar tareas pendientes y redistribuirlas si hace falta.
- **Cambios realizados y evidencia asociada**: Se probó el flujo completo: Python envía las consultas, n8n consulta a Gemini y Python guarda los resultados.
- **Decisiones y motivos**:
    - Los profesores sugirieron evaluar la opción de que las consultas lleguen en lotes. Se decide que el procesador envíe las consultas a n8n en lotes de 10 en lugar de una por una, y los profesores lo aprobaron.
    - Andrés adapta el procesador a lotes y Agostina adapta el workflow.
    - Como mejora, Agostina agrega un filtro de seguridad al workflow, en lugar de Laya o Jev.
    - Nabila continúa con las pruebas y la presentación para el martes.
- **Dificultades y cómo se investigaron**: El contrato original es de una consulta por llamada. Los profesores indicaron que la letra es una guía y que el cambio era válido.
- **Uso de IA o ayuda externa y cómo se verificó**: No se utilizó IA en esta reunión.
- **Material generado que se corrigió o descartó y motivo**: El workflow de una consulta por llamada queda guardado en n8n como versión anterior ("Consultas (viejo)"), para usarlo como línea de base en la comparación de la mejora.
- **Próximos pasos y responsables**: Andrés: procesador por lotes. Agostina: workflow por lotes y filtro de seguridad. Nabila: pruebas y presentación.

---

- **Fecha y participantes**: 12/12/2026 - Nabila
- **Propósito de la sesión**: Continuar con las pruebas del procesador y completar el registro de resultados.
- **Cambios realizados y evidencia asociada**:
    - Se ejecutaron los tres casos propios (`propio_02`, `propio_03` y `propio_04`). Evidencia: commit [52471a5](https://github.com/janddres/SIGC/commit/52471a53613afbc3f5a3dbfb9c1b9f70f4b84754).
    - Se completaron y actualizaron los resultados de los casos propios y de las 12 consultas adicionales. Evidencia: commits [9bc3697](https://github.com/janddres/SIGC/commit/9bc3697b4894517e7f545638460908d55255a9e5) y [fbff419](https://github.com/janddres/SIGC/commit/fbff41908247b02c1137a14f3bd764b11a96d8ec).
    - Se hizo una segunda ejecución para comprobar que las consultas ya procesadas no se enviaran otra vez.
- **Decisiones y motivos**: Se registran tanto los resultados correctos como las diferencias entre lo esperado y lo observado, para identificar posibles mejoras.
- **Dificultades y cómo se investigaron**: Hubo que iniciar n8n desde la copia local actual del proyecto y configurar la carpeta de entrada para las consultas adicionales. Luego se verificó que el procesador recibiera y guardara bien los resultados.
- **Uso de IA o ayuda externa y cómo se verificó**: Se usó IA como apoyo para organizar las pruebas y redactar la documentación. Los resultados se verificaron en `resultados/resultados_completos.json`, comparándolos con la base de conocimiento.
- **Material generado que se corrigió o descartó y motivo**: Se registraron las diferencias en `consulta_013`, clasificada como `resolved` cuando se esperaba `needs_review`, y en `consulta_016`, cuya respuesta no incluyó todos los requisitos esperados.
- **Próximos pasos y responsables**: Cuando estén las mejoras, volver a ejecutar las 12 consultas públicas para comparar antes y después. Continuar con la presentación en Canva.

---

- **Fecha y participantes**: 12/12/2026 al 13/12/2026 - Agostina
- **Propósito de la sesión**: Incorporar al workflow por lotes un filtro de seguridad, como mejora sugerida por los profesores, y evaluarlo con pruebas antes y después.
- **Cambios realizados y evidencia asociada**:
    - Se agregó al nodo Code in JavaScript2 una revisión de cada consulta: lista negra de frases de manipulación (inyección de prompt), detección de datos personales (cédula y tarjeta) y largo máximo de 1000 caracteres.
    - Se agregó un nodo Filter ("Filtro de seguridad") que solo deja pasar a Gemini las consultas permitidas.
    - Se modificó el nodo Code in JavaScript final para responder las consultas bloqueadas como needs_review, sin usar Gemini, manteniendo el orden del lote.
    - Se eliminaron dos nodos sueltos que no se ejecutaban.
    - Workflow publicado y exportado. Evidencia: commit [79de3e2](https://github.com/janddres/SIGC/commit/79de3e2).
- **Decisiones y motivos**:
    - Se eligió un filtro dentro de n8n porque no requiere instalar nada, respeta el uso de la biblioteca estándar en Python y se puede explicar fácilmente.
    - Se descartaron Laya y Jev: Jev es un servicio pago y Laya necesita instalación y entrenamiento.
- **Dificultades y cómo se investigaron**: Como el workflow recibe lotes, el filtro tuvo que revisar cada consulta por separado y después volver a juntar las respuestas en el mismo orden.
- **Uso de IA o ayuda externa y cómo se verificó**: Se usó Claude como guía para el diseño del filtro y el código de los nodos. Se verificó con pruebas: un lote con una consulta normal y una maliciosa, y un lote con cuatro consultas maliciosas. En la línea de base (workflow anterior, sin filtro) la consulta con cédula llegó a Gemini; con el filtro quedó bloqueada antes.
- **Material generado que se corrigió o descartó y motivo**: Se evaluó usar solo la lista negra, pero se agregaron la detección de datos personales y el largo máximo para proteger también la privacidad.
- **Próximos pasos y responsables**: Correr las 12 consultas públicas con el filtro activo para comprobar que no bloquea preguntas normales (Nabila).

---

- **Fecha y participantes**: 12/12/2026 al 13/12/2026 - Andrés
- **Propósito de la sesión**: Eliminar validaciones duplicadas y cambiar la biblioteca de comunicación HTTP.
- **Cambios realizados y evidencia asociada**:
    - Se eliminan 3 validaciones que estaban duplicadas en processor.py y http_client.py.
    - Se sustituye la biblioteca requests por urllib para la comunicación HTTP.
- **Decisiones y motivos**: requests es más cómoda, pero requiere instalación, y urllib viene incluida en Python. Para este proyecto no hay motivos técnicos para usar requests.
- **Dificultades y cómo se investigaron**: Revisión del código para encontrar validaciones duplicadas.
- **Uso de IA o ayuda externa y cómo se verificó**: Se consultó a la IA por posibles validaciones duplicadas. Después de la modificación se probó el funcionamiento.
- **Material generado que se corrigió o descartó y motivo**: Cambios en el código de processor y http_client.
- **Próximos pasos y responsables**: Probar con más preguntas y avanzar en mejoras.

---

- **Fecha y participantes**: 13/12/2026 - Nabila
- **Propósito de la sesión**: Actualizar el entorno de trabajo, comprobar el workflow con el filtro de seguridad activo y registrar los resultados de las nuevas pruebas.
- **Cambios realizados y evidencia asociada**:
    - Actualicé mi copia del proyecto con la rama Nabila1 y los cambios de main.
    - Inicié Docker y levanté n8n localmente con `docker compose up -d`.
    - Importé el workflow actualizado y resolví un conflicto con la ruta del webhook, desactivando el workflow anterior y activando el nuevo.
    - Ejecuté otra vez el procesador con las 12 consultas originales.
    - Comprobé en el historial de n8n que las consultas llegaron en dos lotes, uno de 10 y otro de 2, y que todas pasaron por el nodo Filter.
    - El procesador recibió 8 respuestas `resolved` y 4 `needs_review`, sin errores técnicos: el filtro no bloqueó ninguna consulta normal.
    - Agregué los resultados a `docs/pruebas.md`. Evidencia: commit [eadce2e](https://github.com/janddres/SIGC/commit/eadce2ecd46ead7e55edb6fdda6f5fc095ee1cce).
- **Decisiones y motivos**: Se conservan los resultados anteriores como respaldo y se hace una nueva ejecución para comprobar el workflow actualizado sin perder los datos previos.
- **Dificultades y cómo se investigaron**: Al activar el nuevo workflow apareció un conflicto porque otro workflow usaba la misma ruta del webhook. Se desactivó el anterior y se pudo activar el nuevo. También se comprobó que el procesador no volviera a enviar consultas ya procesadas.
- **Uso de IA o ayuda externa y cómo se verificó**: Se usó IA como apoyo para entender los pasos de configuración y organizar la documentación. Los resultados se verificaron con la ejecución real del procesador y el historial de n8n.
- **Material generado que se corrigió o descartó y motivo**: Se guardó una copia de los resultados anteriores antes de la nueva ejecución, para poder compararlos.
- **Próximos pasos y responsables**: Revisar la diferencia entre los resultados de esta ejecución y los que muestra la interfaz web desarrollada por Andrés. Continuar con la integración y las pruebas.

---

- **Fecha y participantes**: 13/12/2026 - Agostina
- **Propósito de la sesión**: Ordenar el repositorio para la entrega.
- **Cambios realizados y evidencia asociada**:
    - Se sacaron del repositorio `config.json` y `resultados/resultados_completos.json`, que se generan en cada computadora, y se agregaron al `.gitignore`. Se agregó `resultados/.gitkeep` para que la carpeta exista al clonar.
    - Se exportó otra vez el workflow final, sin los nodos sueltos. Evidencia: commit [79de3e2](https://github.com/janddres/SIGC/commit/79de3e2).
- **Decisiones y motivos**: La consigna pide que `config.json` no se suba: cada integrante lo crea copiando `config.example.json`. Así tampoco se sube por error ninguna configuración personal.
- **Dificultades y cómo se investigaron**: La línea `config.json` del `.gitignore` estaba comentada, por eso el archivo se había subido. Se detectó revisando la lista de archivos con `git ls-files`.
- **Uso de IA o ayuda externa y cómo se verificó**: Se usó Claude para revisar qué archivos sobraban o faltaban según la lista de entregables. Se verificó comparando con la consigna y revisando que el workflow no tuviera claves (`Select-String "AIza"`).
- **Material generado que se corrigió o descartó y motivo**: Ninguno.
- **Próximos pasos y responsables**: Completar diseño (Andrés: persistencia y errores), README y presentacion/README.md (Nabila). Prueba desde una copia limpia y ensayo de la defensa (todos).

---

- **Fecha y participantes**: 13/12/2026 - Andrés
- **Propósito de la sesión**: Revisar y preparar la interfaz web, verificando el funcionamiento de Flask y la configuración del entorno de ejecución.
- **Cambios realizados y evidencia asociada**:
    - Se crea carpeta contendora de los archivos, se crean los objetos correspondientes.
    - Se revisó la estructura de la aplicación web desarrollada con Python, Flask, HTML y CSS.
    - Se verificaron las dependencias instaladas en el entorno virtual.
- **Decisiones y motivos**: No incluir la carpeta venv en el repositorio, ya que cada integrante debe contar con su propio entorno virtual. Se utilizará requirements.txt para facilitar la instalación de las dependencias y un archivo BAT para simplificar el inicio de la aplicación.
- **Dificultades y cómo se investigaron**: Se analiza las diferencia entre instalar Flask localemente o en un entorno.
- **Uso de IA o ayuda externa y cómo se verificó**: Se utilizó IA para analizar la configuración del entorno virtual, las dependencias de Flask y la automatización del inicio de la aplicación.
- **Material generado que se corrigió o descartó y motivo**: Se generan 3 objetos para la interfaz web y la capeta contenedores
- Se descartó la posibilidad de incluir la carpeta venv en el repositorio, debido a que contiene dependencias específicas del entorno local.
- **Próximos pasos y responsables**: Testing de interfaz en cada usuario y cambio de nombre a INTEGRA.

---

- **Fecha y participantes**: 14/12/2026 - Nabila
- **Propósito de la sesión**: Comprobar el funcionamiento de la interfaz web en la versión actualizada del proyecto INTEGRA, recuperar los resultados de las pruebas realizadas, avanzar con la preparación de la presentación final y ensayo de la defensa.
- **Cambios realizados y evidencia asociada**:
  - Descarga de la versión actualizada del repositorio desde GitHub.
  - Configuración del entorno local e instalación de las dependencias necesarias para ejecutar la interfaz web.
  - Verificación de la interfaz web y visualización correcta de las 12 consultas procesadas: 8 con estado `resolved` y 4 con estado `needs_review`.
  - Incorporación del enlace de la presentación de Canva en el README. Evidencia: commit [54a7dc2](https://github.com/janddres/INTEGRA/commit/54a7dc2d3cf60134e892dcc04174c449621019bf)
- **Decisiones y motivos**: Se acordó unificar el nombre del proyecto como INTEGRA.
- **Dificultades y cómo se investigaron**: No hubieron dificultades en esta instancia.
- **Uso de IA o ayuda externa y cómo se verificó**: Se utilizó IA como apoyo para interpretar los mensajes de error y orientar la recuperación de los resultados. Las indicaciones se verificaron ejecutando los comandos y comprobando que la interfaz cargara correctamente.
- **Material generado que se corrigió o descartó y motivo**: Se cambió y actualizó el nombre del proyecto y todas las referencias al mismo por el nombre "INTEGRA". Se descartó el nombre anterior "SIGC" por la dificultad al momento de pronunciarlo. Evidencia: commit [1610404](https://github.com/janddres/INTEGRA/commit/16104040d1c033f6374b6a9f496d2460defe6637)
- **Próximos pasos y responsables**:
  - Participar en la mentoría virtual de las 18:00 para resolver dudas.
  - Reunirse con Andrés y Agostina para coordinar el guion, las diapositivas y la demostración del sistema.
  - Practicar la exposición, para tratar de que la presentación no supere los 8\10 minutos establecidos por los profesores.
  - Revisar que el repositorio y la documentación estén actualizados.

---

- **Fecha y participantes**: 14/12/2026 - Andrés
- **Propósito de la sesión**: Documentar la incorporación de la interfaz web al proyecto y facilitar su configuración y ejecución en los equipos de los integrantes.
- **Cambios realizados y evidencia asociada**:
    - Se incorporó una sección específica sobre la interfaz web en el README.
    - Se documentó la configuración inicial del entorno virtual de Python.
    - Se agregaron los comandos para crear y activar el entorno virtual e instalar las dependencias desde requirements.txt
    - Se documentó la ejecución de la interfaz mediante el archivo iniciar_web.bat
    - Se indicó la dirección local desde la cual se accede a la aplicación web.
- **Decisiones y motivos**: Se decidió separar las instrucciones de configuración inicial de las instrucciones de ejecución habitual. De esta manera, cada integrante debe configurar su entorno una sola vez y luego puede iniciar la interfaz mediante el archivo BAT.
- **Dificultades y cómo se investigaron**: Se revisó cómo documentar correctamente las dependencias y los pasos necesarios para ejecutar la aplicación en un equipo diferente al de desarrollo.
- **Uso de IA o ayuda externa y cómo se verificó**: Se utilizó IA para incorporar y organizar el nuevo material con el existente.
- **Material generado que se corrigió o descartó y motivo**: Se utilizó IA para organizar y redactar las instrucciones de configuración y ejecución. Se verificaron los comandos y el funcionamiento del archivo BAT en el entorno local.
- **Próximos pasos y responsables**: Verificar con los demas integrantes el estado del README

---

- **Fecha y participantes**: 14/12/2026 - Andrés
- **Propósito de la sesión**: Mejorar la presentación de los mensajes de la interfaz web cuando no es posible cargar los resultados del procesamiento.
- **Cambios realizados y evidencia asociada**:
    - Se modificó el manejo de la excepción FileNotFoundError en app.py para contemplar la ausencia del archivo resultados_completos.json.
    - Se creó la plantilla error.html para centralizar la presentación de mensajes informativos.
    - Se configuró un mensaje para indicar que todavía no hay resultados disponibles cuando el archivo JSON no existe.
    - Se configuró otro mensaje para informar cuando el archivo JSON presenta un formato incorrecto (JSONDecodeError).
- **Decisiones y motivos**: Se decidió utilizar una única plantilla error.html para ambas situaciones, diferenciando los mensajes según el tipo de excepción. El objetivo es ofrecer una visualización más amigable, evitar mostrar rutas internas del equipo y separar los mensajes informativos de la presentación habitual de resultados.
- **Dificultades y cómo se investigaron**: Se identificó que, cuando no existía el archivo de resultados, la aplicación mostraba un mensaje técnico con la ruta local del archivo. Se revisó el manejo de excepciones en Flask y la comunicación entre app.py y las plantillas HTML
- **Uso de IA o ayuda externa y cómo se verificó**: Se utilizó IA para analizar el manejo de excepciones, proponer una plantilla común y mejorar los mensajes presentados al usuario. Se verificaron los cambios mediante pruebas de la interfaz web.
- **Material generado que se corrigió o descartó y motivo**: 
- Se creó error.html como plantilla común para los mensajes informativos.
- Se descartó mostrar directamente los detalles técnicos de las excepciones al usuario.
- **Próximos pasos y responsables**: Completar las pruebas de los escenarios de archivo inexistente, archivo válido y archivo JSON con formato incorrecto