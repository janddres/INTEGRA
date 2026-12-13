
# Bitácora del equipo "INTEGRA"

## Integrantes y acuerdos

Integrantes: Nabila, Agostina y Andrés. 

Responsabilidades (acordadas el 08/12/2026):
- Agostina: workflow de n8n y prompt de Gemini. La revisa Andrés.
- Andrés: procesador Python y pruebas técnicas. Lo revisa Nabila.
- Nabila: resultados esperados, casos propios, registro de pruebas y presentación. La revisa Agostina.
- Todos: bitácora, diseño, integración, mejora y ensayo de la defensa.

Revisión entre pares: cada integrante trabaja en su propia rama y otro integrante revisa los cambios antes de unirlos a main.



## Registro de trabajo

- **Fecha y participantes**: 01/12/2026 - Nabila, Agostina y Andrés
- **Propósito de la sesión**: Primer encuentro y coordinación del trabajo inicial. 
	No se asignan responsabilidades iniciales. Se acordarán en los siguientes dias.
- **Cambios realizados y evidencia asociada**: No se ralizaron cambios en esta reunión.
- **Decisiones y motivos**: Se decide leer la documentación a fin de comprender el proyecto propuesto. También se acuerda, en principio, tener el proyecto básico funcionando y a partir de allí sí poder avanzar con posibles mejoras sobre el mismo para poder llegar al menos con lo mínimo necesario resuelto. Se decide utilizar las plantillas proporcionadas en el curso para facilitar la tarea de las diferentes documentaciones con un orden ya propuesto y funcional. Nos pusimos de acuerdo en tener en cuenta la charla de la clase pasada sobre la IA y su uso Ético.
- **Dificultades y cómo se investigaron**: No se identifican graves dificultades en esta reunión. Solamente una alta dedicación horaria laboral de los integrantes que se resuelven haciendo un pequeño calendario con posibles horarios disponibles de cada uno. 
- **Uso de IA o ayuda externa y cómo se verificó**: No se utilizó IA en esta reunión.
- **Material generado que se corrigió o descartó y motivo**: 
- **Próximos pasos y responsables**: Generar una división del trabajo. Chequear que tengamos las especificaciones técnicas requeridas para correr la solución propuesta en base a la guia propuesta por los docentes.
- **Temas tratados**: Se trata los dias y horarios disponibles de los integrantes del equipo. 
- **Tareas realizadas**: Se creó el repositorio en Git, se asignaron los colaboradores. Se creó un gmail compartido para el uso de n8n aunque sea luego local. 
---------------------------------------------------------------------------------------------------------------------------

 **Fecha y participantes**: 7/12/2026 - Nabila, Andrés y Agostina - Comunicación por el grupo de whatsapp
- **Propósito: Conocer el estado de situación de un posible avance antes de la clase del día siguiente.
Andrés: con la cuenta compartida de gmail del grupo creó un trello para la organización grupal con algunas tareas iniciales.
Nabila: recoge datos básicos de cada uno y consulta si el nombre será el mismo que el proyecto SIGC o cuál para una presentación que está comenzando en canva también con la cuenta del grupo.
Agostina: Imprime una posible división de tareas realizadas con la ayuda de Claude (IA) y realiza unos primeros visuales de apoyo para el grupo en el desarrollo de la solución con la herramienta de IA conocida en este curso NAPKIN.

El nombre SIGC se decice para el proyecto, el grupo en sí se llama INTEGRA que es más fácil de pronunciar, hace alusión directa a la solución planteada que integra varias herramientas, es corto y concreto.

----------------------------------------------------------------------------------------------------------------------------

- **Fecha y participantes**: 08/12/2026 - Nabila, Agostina y Andrés
- **Propósito de la sesión**: Segundo encuentro, distribución de tareas y comenzar las que se puedan.
- **Cambios realizados y evidencia asociada**:
    - Andrés: código inicial del procesador y bitácora ([68738a0](https://github.com/janddres/SIGC/commit/68738a0), [6b23a00](https://github.com/janddres/SIGC/commit/6b23a00)), separación de sesiones en la bitácora ([645f7a8](https://github.com/janddres/SIGC/commit/645f7a8)), reorganización de objetos Python ([5751a57](https://github.com/janddres/SIGC/commit/5751a57)), consultas adicionales en inbox ([1722c9c](https://github.com/janddres/SIGC/commit/1722c9c)) y unión de su rama a main ([0394bfa](https://github.com/janddres/SIGC/commit/0394bfa)).
    - Agostina: documentación inicial, diseño y bitácora ([d765fb7](https://github.com/janddres/SIGC/commit/d765fb7)).
    - Nabila: comenzó a completar la tabla de registro de pruebas, incorporando nuevas preguntas, identificadores y resultados esperados. Este avance se realizó inicialmente en su repositorio personal y luego se trasladó al repositorio grupal ([`538eb67`](https://github.com/Nabila-Barea/SIGC/commit/538eb675c7a7d60d0e6d931856d0f37721c32e41)).
- **Decisiones y motivos**: Se decide distribuir las actividades de la siguiente manera: 
    - Agostina: workflow de n8n y prompt de Gemini, Testing: andrés
    - Andrés: Procesador Python y pruebas técnicas, Testing: Nabila
    - Nabila: Resultado esperado de las consultas, casos propios, registro en docs y armado de la presentación, Testing: Agostina
    - Todos Bitácora, diseño, integración, mejora y ensayo de la defensa, Testing: todos
	Cada uno se sintió cómodo con lo que le tocó y eso motivo a la aceptación unánime de dicha división.
- **Dificultades y cómo se investigaron**: No se indentifican dificultades en esta reunión.
- - **Uso de IA o ayuda externa y cómo se verificó**: Se usó Claude (IA) para preparar una propuesta de reparto de tareas y un plan de trabajo por días. La propuesta se revisó y se ajustó en equipo durante la clase antes de aceptarla.
- **Material generado que se corrigió o descartó y motivo**: Primeros objetos python. Uno de los objetos se descartó porque enviaba preguntas con interacción del usuario es src/reader_yield.py. El otro objeto que se eliminó es src/knowledgebase.py, es interactuaba con la base de conocimientos y no era necesario, el n8n interactúa con la base.
- **Próximos pasos y responsables**: Las definidas en decisiones.
- **Temas tratados**: Distribución y metodología del trabajo, disponibilidad horaria, análisis del bosquejo del flujo total de la solución y de los estados que esperábamos en los casos de pruebas.
- **Tareas realizadas**: Comienzo del workflow de n8n, actualización de esta bitácora, y comienzo de resolución de los estados de respuestas esperadas en las preguntas planteadas por los profesores en inbox. Se acuerda que cada quien será principal responsable de la tarea así evitamos grandes conflictos por lo menos al comienzo.

 - **Alternativas evaluadas**: Los profesores señalaron posibles inconvenientes de un flujo lineal, en el que un modelo generativo (Gemini) se encarga tanto de clasificar como de redactar. Sugirieron evaluar modelos de decisión como Laya (código abierto, se ejecuta localmente) o Jev (servicio de TypeSafe AI), que devuelven directamente una opción de una lista o un sí/no en lugar de texto, y que podrían usarse para clasificar o derivar las consultas antes de llamar a Gemini. Lo consideraron más importante que recibir las consultas desde otro lugar, como el correo electrónico. El equipo decidió no incorporarlos por ahora, para priorizar tener la solución básica funcionando, pero no se descartan si queda tiempo.
___________________________________________________________________________________________________________________

 9/12 al 11/12 - Avance particular en las tareas asignadas.


- **Fecha y participantes**: 09/12/2026 al 10/12/2026 - Agostina
- **Propósito de la sesión**: Armar, probar y publicar el workflow de n8n.
- **Cambios realizados y evidencia asociada**: Workflow terminado y publicado: Webhook → lectura de la base de conocimiento → Gemini → control del formato → respuesta. Exportado como workflow.json en la rama Agos. 
Evidencia: commit [99d23d0](https://github.com/janddres/SIGC/commit/99d23d0) (workflow) y commit [1691e43](https://github.com/janddres/SIGC/commit/1691e43) (bitácora).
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
- **Cambios realizados y evidencia asociada**: Preparé los casos de prueba iniciales y organicé las consultas adicionales, identificadas desde consulta_013 hasta consulta_024, para realizar nuevas pruebas. También colaboré con el registro y la revisión de los resultados obtenidos: 8 consultas quedaron en estado resolved y 4 en needs_review. Evidencia: commit [d2f3a97](https://github.com/janddres/SIGC/commit/d2f3a977a847446d58b715988e88ace52d513980)
- **Dificultades y cómo se investigaron**:  Durante las primeras pruebas se detectó que las consultas ya procesadas volvían a enviarse al ejecutar nuevamente el procesador. Se comunicó esta situación a Andrés para revisar la persistencia de los estados. Posteriormente, se incorporaron validaciones para evitar el reenvío de consultas ya respondidas.
- **Respuestas no fundamentadas**: Se tuvo en cuenta que las respuestas del sistema deben basarse en la información disponible en knowledge/knowledge_base.md, evitando inventar datos cuando la documentación no contiene información suficiente.
- **Decisiones de derivación**: Se consideró necesario derivar a revisión humana aquellas consultas que no podían responderse con suficiente seguridad utilizando la información disponible en la base de conocimiento. En las pruebas iniciales, esta situación se presentó en los casos 009, 010, 011 y 012.
- **Uso de IA o ayuda externa y cómo se verificó**: Utilicé IA como apoyo para organizar las consultas de prueba, revisar los resultados y mejorar la redacción del registro. La información se verificó comparando las respuestas obtenidas con la base de conocimiento y los resultados del procesador.
- **Material generado que se corrigió o descartó y motivo**: Se identificó un problema con la persistencia de los estados, ya que las consultas procesadas volvían a enviarse al ejecutar nuevamente el procesador. Se informó esta situación a Andrés para su revisión.
- **Próximos pasos y responsables**: Continuar con las pruebas adicionales y actualizar el registro de resultados. 


- **Fecha y participantes**: 09/12/2026 al 11/12/2026 - Andrés
- **Propósito de la sesión**: Cambios en el procesador
- **Cambios realizados y evidencia asociada**: Cambio en la estructura, se incorpora el archivo config.json, se sustituyó main por processor y n8nClient por http_client, se crearon validaciones para no enviar nuevamente preguntas ya respondidas.
- **Decisiones y motivos**: Se decide integrar config.json para permitir mayor escalabilidad al producto, los otros cambios obedecen a consignas del proyecto.
- **Dificultades y cómo se investigaron**: Se identificó un problema con la persistencia de los estados, ya que las consultas que ya habían sido procesadas volvían a enviarse al ejecutar nuevamente el procesador. A partir de este problema, se incorporaron validaciones para evitar el reenvío de consultas ya respondidas.
- **Uso de IA o ayuda externa y cómo se verificó**: Se consulta a IA la incorporación de mas elementos a config.json, se incorpora el tamaño del lote de preguntas.
- **Material generado que se corrigió o descartó y motivo**: Se generó config.json, se corrigió processor y http_client
- **Próximos pasos y responsables**: Verificar funcionamiento y analizar mejoras



_____________________________________________________________________________________________________________________________


- **Fecha y participantes**: 11/12/2026 - Nabila, Andrés y Agostina
- **Propósito de la sesión**: Principalmente la puesta a punto en equipo de los avances particulares. Chequear el flujo funcionando, analizar tareas pendientes y realizar una nueva división en caso de ser necesario. 
- **Cambios realizados y evidencia asociada**:
- **Decisiones y motivos**:
- **Dificultades y cómo se investigaron**: 
- **Uso de IA o ayuda externa y cómo se verificó**:
- **Material generado que se corrigió o descartó y motivo**:
- **Próximos pasos y responsables**:

___________________________________________________________________________________________________________________

- **Fecha y participantes**: 12/12/2026 - Nabila
- **Propósito de la sesión**: Continuar con las pruebas del procesador y completar el registro de resultados.
- **Cambios realizados y evidencia asociada**:
  - Se ejecutaron los tres casos propios (`propio_02`, `propio_03` y `propio_04`), Evidencia: commit [52471a5](https://github.com/janddres/SIGC/commit/52471a53613afbc3f5a3dbfb9c1b9f70f4b84754).
  - Se completaron y actualizaron los resultados de los casos propios y las 12 consultas adicionales. Evidencias: commits [9bc3697](https://github.com/janddres/SIGC/commit/9bc3697b4894517e7f545638460908d55255a9e5) y [fbff419](https://github.com/janddres/SIGC/commit/fbff41908247b02c1137a14f3bd764b11a96d8ec).
  - Se realizó una segunda ejecución para comprobar que las consultas ya procesadas no se enviaran nuevamente.
- **Decisiones y motivos**: Se decidió mantener registrados tanto los resultados correctos como las diferencias entre el comportamiento esperado y el observado, para identificar posibles mejoras.
- **Dificultades y cómo se investigaron**: Se necesitó iniciar n8n desde la copia local actual del proyecto y configurar la carpeta de entrada para ejecutar las consultas adicionales. Luego se verificó que el procesador pudiera recibir y guardar los resultados correctamente.
- **Uso de IA o ayuda externa y cómo se verificó**: Se utilizó IA como apoyo para organizar las pruebas y redactar la documentación. Los resultados se verificaron consultando el archivo `resultados/resultados_completos.json` y comparándolos con la información de la base de conocimientos.
- **Material generado que se corrigió o descartó y motivo**: Se registraron las diferencias encontradas en `consulta_013`, que fue clasificada como `resolved` cuando se esperaba `needs_review`, y en `consulta_016`, cuya respuesta no incluyó todos los requisitos esperados.
- **Próximos pasos y responsables**: Esperar la finalización de mejoras y volver a ejecutar las 12 consultas públicas para comparar los resultados antes y después del cambio. También continuar trabajando en la presentación del proyecto en Canva.


__________________________________________________________________

- **Fecha y participantes**: 12/12/2026 al 13/12/2026 - Agostina
- **Propósito de la sesión**: Incorporar al workflow por lotes un filtro de seguridad sugerido por los profesores, y evaluarlo con pruebas antes y después.
- **Cambios realizados y evidencia asociada**:
    - Se agregó al nodo Code in JavaScript2 una revisión de cada consulta: lista negra de frases de manipulación (inyección de prompt), detección de datos personales (cédula y tarjeta) y largo máximo de 1000 caracteres.
    - Se agregó un nodo Filter ("Filtro de seguridad") que solo deja pasar a Gemini las consultas permitidas.
    - Se modificó el nodo Code in JavaScript final para responder las consultas bloqueadas como needs_review, sin usar Gemini, manteniendo el orden del lote.
    - Se eliminaron dos nodos sueltos que no se ejecutaban.
    - Workflow publicado y exportado. Evidencia: commit [COMPLETAR](https://github.com/janddres/SIGC/commit/COMPLETAR).
- **Decisiones y motivos**:
    - Se eligió un filtro dentro de n8n porque no requiere instalar nada, respeta el uso de la biblioteca estándar en Python y se puede explicar fácilmente.
    - Se descartaron Laya y Jev: Jev es un servicio pago y Laya necesita instalación y entrenamiento.
- **Dificultades y cómo se investigaron**: El workflow pasó a recibir lotes de consultas, así que el filtro tuvo que revisar cada consulta del lote por separado y volver a juntar las respuestas en el mismo orden.
- **Uso de IA o ayuda externa y cómo se verificó**: Se usó Claude como guía para el diseño del filtro y el código de los nodos. Se verificó con pruebas: un lote con una consulta normal y una maliciosa, y un lote con cuatro consultas maliciosas.
- **Material generado que se corrigió o descartó y motivo**: Se evaluó usar solo la lista negra, pero se agregaron la detección de datos personales y el largo máximo para proteger también la privacidad.
- **Próximos pasos y responsables**: Correr las 12 consultas públicas con el filtro activo para comprobar que no bloquea preguntas normales (equipo).

__________________________________________________________________


- **Fecha y participantes**: 12/12/2026 al 13/12/2026 - Andrés
- **Propósito de la sesión**: Se eliminas validaciones duplicada, se cambia la libreria de comunicación HTTP
- **Cambios realizados y evidencia asociada**:
    - Se eliminan 3 validación que estaban duplicadas en processor.py y http_client.py
    - Se sustituye la biblioteca requeste por urllib par comunicaciés HTTP, si bien la biblioteca request es mas comomda y sencilla de utilizar para este proyecto no hay argumentos tecnicos para utlizarla teniendo en cuenta que requiere instalación y urllib esta incluida en python.
- **Decisiones y motivos**:
    - Por el momento no hay argumentos tecnicos para utlizarla request teniendo en cuenta que requiere instalación y urllib esta incluida en python.
- **Dificultades y cómo se investigaron**: Revisión de codigo para verificar duplicaciones de validaciones.
- **Uso de IA o ayuda externa y cómo se verificó**: Se consulta posibles validaciones duplicadas, luego de la modificación se realiza testing de funcionamiento.
- **Material generado que se corrigió o descartó y motivo**: Cambio en codigo de processor y http_client
- **Próximos pasos y responsables**: Realizar testing con mas preguntas y avanzar en mejoras

__________________________________________________________________

- **Fecha y participantes**: 13/12/2026 - Nabila
- **Propósito de la sesión**: Actualizar el entorno de trabajo, comprobar el funcionamiento del workflow con el filtro de seguridad activo y registrar los resultados de las nuevas pruebas.
- **Cambios realizados y evidencia asociada**:
  - Actualicé mi copia del proyecto descargando la versión de la rama Nabila1 con los cambios de main.
  - Inicié Docker y levanté n8n localmente mediante el comando `docker compose up -d`.
  - Importé el workflow actualizado y resolví un conflicto con la ruta del webhook, desactivando el workflow anterior y activando el nuevo.
  - Ejecuté nuevamente el procesador de Python con las 12 consultas originales.
  - Comprobé en el historial de n8n que las consultas llegaron en dos bloques, uno de 10 y otro de 2, y que todas pasaron por el nodo Filter.
  - El procesador recibió 8 respuestas en estado `resolved` y 4 en `needs_review`, sin errores técnicos.
  - Agregué los resultados de esta ejecución a `docs/pruebas.md`.  Evidencia: commit [eadce2e](https://github.com/janddres/SIGC/commit/eadce2ecd46ead7e55edb6fdda6f5fc095ee1cce).
- **Decisiones y motivos**: Se decidió conservar los resultados anteriores como respaldo y realizar una nueva ejecución para comprobar el funcionamiento del workflow actualizado sin perder los datos previos.
- **Dificultades y cómo se investigaron**: Al intentar activar el nuevo workflow apareció un conflicto porque otro workflow utilizaba la misma ruta del webhook. Se identificó el workflow anterior, se desactivó y luego se pudo activar el nuevo. También se comprobó que el procesador no volviera a enviar consultas que ya estaban registradas como procesadas.
- **Uso de IA o ayuda externa y cómo se verificó**: Se utilizó IA como apoyo para comprender los pasos de configuración y organizar la documentación. Los resultados se verificaron mediante la ejecución real del procesador y el historial de n8n.
- **Material generado que se corrigió o descartó y motivo**: Se conservó una copia de los resultados anteriores antes de realizar la nueva ejecución, para poder comparar los resultados y evitar perder información.
- **Próximos pasos y responsables**: Revisar la diferencia entre los resultados de la nueva ejecución y los que muestra la interfaz web desarrollada por Agostina. Continuar con la integración y las pruebas del proyecto.
