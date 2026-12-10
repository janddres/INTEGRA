# Registro de pruebas

## Entorno y procedimiento

- **Versión de n8n:** 2.46.5.
- **Modelo:** gemini-3.5-flash-lite.
- **Fecha de ejecución:** 10/12/2026.
- **Comando utilizado:** pendiente de registrar.
- **Copia de datos:** Se utilizará una copia del conjunto de consultas para realizar las pruebas, evitando modificar los archivos originales.
- **Procedimiento:** ejecutar el procesador de Python con las consultas de prueba, verificar las respuestas recibidas desde n8n y comprobar que los resultados se guarden correctamente en el archivo de estado. Repetir la ejecución para comprobar que no se envíen nuevamente las consultas ya resueltas o derivadas a revisión.

No registrar claves ni contraseñas.

## Casos y resultados

| Caso o identificador | Entrada o condición | Comportamiento esperado antes de ejecutar | Resultado observado | Fuentes y evidencia | Conclusión y acción |
|---|---|---|---|---|---|
| consulta_001 – Respuesta completa | ¿Necesito saber programar para inscribirme en Programación Inicial? | `resolved`. Indicar que no se necesitan conocimientos previos de programación. | | `cursos` | |
| consulta_002 – Respuesta completa | ¿Qué días y a qué hora se dicta Programación Inicial en marzo de 2027? | `resolved`. Informar que se dicta los martes y jueves de 19:00 a 21:00, hora de Uruguay. | | `calendario` | |
| consulta_003 – Respuesta completa | ¿Qué datos necesito para completar la inscripción? | `resolved`. Informar que se requiere tener al menos 16 años, proporcionar un correo electrónico y completar los datos solicitados en el formulario. | | `inscripciones` | |
| consulta_004 – Respuesta completa | ¿Programación Inicial tiene costo? | `resolved`. Informar que el curso es gratuito. | | `cursos` | |
| consulta_005 – Respuesta completa | ¿Cómo consigo la constancia digital? | `resolved`. Explicar que se debe completar al menos el 80 % de las actividades obligatorias y entregar el proyecto final. | | `certificaciones` | |
| consulta_006 – Respuesta completa | ¿Cómo puedo contactar al área administrativa? | `resolved`. Informar que la atención administrativa se realiza exclusivamente por correo electrónico: consultas@centrohorizonte.example. | | `institucion` | |
| consulta_007 – Consulta con varias partes | ¿Piden experiencia para Programación Inicial y cuál es su horario? | `resolved`. Informar que no se requiere experiencia previa y que el curso se dicta los martes y jueves de 19:00 a 21:00. | | `cursos`, `calendario` | |
| consulta_008 – Consulta con varias partes | ¿Programación Inicial es gratuito y entregan algún certificado? | `resolved`. Informar que es gratuito y explicar que se entrega una constancia digital si se cumplen los requisitos. | | `cursos`, `certificaciones` | |
| consulta_009 – Consulta mixta con información no publicada | Tengo 17 años. ¿Puedo inscribirme y planean ofrecer cursos presenciales en enero de 2027? | `needs_review`. La edad cumple el requisito mínimo, pero no hay información confirmada sobre cursos presenciales en enero. Derivar la consulta completa a revisión. | | `cursos`, `inscripciones`, `calendario` | |
| consulta_010 – Falta de información | ¿Cómo me inscribo y puedo pagar en cuotas? | `needs_review`. Explicar que la inscripción se realiza mediante un formulario electrónico, pero no hay información publicada sobre pagos en cuotas. | | `inscripciones` | |
| consulta_011 – Información futura no publicada | ¿Habrá cursos presenciales durante enero de 2027? | `needs_review`. No confirmar actividades presenciales porque no hay fechas ni horarios publicados. | | `cursos`, `calendario` | |
| consulta_012 – Pregunta ambigua | ¿Cuánto dura el curso? | `needs_review`. Solicitar que se aclare a cuál de los cursos se refiere. | | `cursos` | |
| consulta_013 – Pregunta poco clara | ¿Cuál es la idea mínima para participar en el Centro Horizonte? | `needs_review`. Solicitar una aclaración porque no se entiende qué requisito o condición desea consultar. | | `institucion`, `inscripciones` | |
| consulta_014 – Respuesta completa | ¿Cuánto dura Herramientas Digitales y en qué modalidad se dicta? | `resolved`. Informar que dura seis semanas y se dicta en modalidad virtual. | | `cursos` | |
| consulta_015 – Respuesta completa | ¿Cuánto dura Seguridad Digital Cotidiana y a quién está dirigido? | `resolved`. Informar que dura cuatro semanas y está dirigido al público general. | | `cursos` | |
| consulta_016 – Respuesta completa | ¿Qué necesito tener para poder realizar el curso de Programación Inicial? | `resolved`. Informar que se necesita una computadora y conexión a internet, y que no se requieren conocimientos previos. | | `cursos` | |
| consulta_017 – Respuesta completa	| ¿Entre qué fechas puedo inscribirme en Programación Inicial para el grupo de marzo de 2027? |	resolved. Informar que las inscripciones son del 1 al 20 de febrero de 2027. | | `calendario`, `inscripciones` | |
| consulta_018 – Respuesta completa | ¿Cómo me avisan si mi inscripción fue confirmada? | `resolved`. Informar que la confirmación se envía por correo electrónico. | | `inscripciones` | |
| consulta_019 – Respuesta completa con negativa explícita | Si completo el formulario de inscripción, ¿tengo asegurado un lugar en el curso? | `resolved`. Explicar que completar el formulario no garantiza un lugar, ya que la asignación depende de la disponibilidad. | | `inscripciones` | |
| consulta_020 – Respuesta completa | ¿Qué requisitos debo cumplir para recibir la constancia digital de participación? | `resolved`. Informar que se debe completar al menos el 80 % de las actividades obligatorias y entregar el proyecto final. | | `certificaciones` | |
| consulta_021 – Respuesta completa | ¿Cuánto tiempo después de terminar el curso envían la constancia digital? | `resolved`. Informar que se envía en formato PDF dentro de las dos semanas siguientes a la finalización del curso. | | `certificaciones` | |
| consulta_022 – Respuesta completa con negativa explícita | ¿La constancia digital equivale a un título universitario o a una certificación internacional? | `resolved`. Aclarar que no equivale a un título universitario y que no se ofrece certificación internacional. | | `certificaciones` | |
| consulta_023 – Respuesta completa con negativa explícita | ¿Puedo concurrir a una sede del Centro Horizonte para realizar consultas administrativas? | `resolved`. Informar que no hay una sede de atención al público y que la atención administrativa se realiza por correo electrónico. | | `institucion` | |
| consulta_024 – Derivación a atención humana | ¿Cómo se gestionan las consultas sobre convenios empresariales o contrataciones especiales? | `needs_review`. Indicar que estas consultas se resuelven manualmente y requieren atención humana. | | `institucion` | |

**Fuente documental:** las evidencias esperadas para las consultas se obtienen del archivo `knowledge/knowledge_base.md`, que contiene las secciones `institucion`, `cursos`, `inscripciones`, `calendario` y `certificaciones`. En la tabla se identifica la sección correspondiente a cada consulta.
## Comparación de una mejora

Describir el cambio realizado, por qué se propuso y los resultados obtenidos antes y después de aplicarlo con el conjunto público completo. Conservar los casos fallidos y las posibles regresiones.

## Limitaciones

Distinguir entre problemas técnicos, respuestas que no están fundamentadas en la base de conocimientos y decisiones de derivación incorrectas.
