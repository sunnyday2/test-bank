import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from common import q,o,build
# AI-103 (Developing AI Apps and Agents on Azure): preguntas de casos ORIGINALES (40 de escenarios, 5 sueltas sobre temas actuales y 2 estudios de caso), con escenarios de varios requisitos y opciones plausibles,
# escritas para este banco según la guía oficial de habilidades de Microsoft (study guide AI-103, versión del 16 de abril de 2026) y su
# ponderación: planificar y administrar 25-30 %, IA generativa y agentes 30-35 %, visión 10-15 %, análisis de texto 10-15 %, extracción 10-15 %.
# No se copió ni se reformuló ninguna pregunta de examinotion.com, examtopics.com ni de otros bancos de examen.
# Los nombres de funciones y servicios de Foundry cambian con frecuencia: conviene contrastar los detalles con la documentación vigente.
PLAN="Planificar y administrar una solución de Azure AI (25-30 %)"
GEN="Implementar soluciones de IA generativa y agentes (30-35 %)"
VIS="Implementar soluciones de visión por computadora (10-15 %)"
TXT="Implementar soluciones de análisis de texto y voz (10-15 %)"
EXT="Implementar soluciones de extracción de información (10-15 %)"
QS=[
# ================= PLANIFICAR Y ADMINISTRAR =================
q(PLAN,"Una fintech aloja en Azure App Service un asistente que llama a un modelo implementado en un recurso de Microsoft Foundry. Seguridad exige: sin claves de API en configuración ni código, tráfico solo por la red privada y que, si se compromete la aplicación, no se pueda usar el recurso desde Internet. ¿Qué dos acciones cumplen los requisitos? (Seleccione dos.)",
  ["Usar la identidad administrada de la aplicación con el rol Foundry User sobre el recurso de Foundry y autenticarse con DefaultAzureCredential",
   "Crear un punto de conexión privado para el recurso, integrarlo con la red virtual de la aplicación y deshabilitar el acceso a la red pública"],
  ["Guardar la clave de API en la configuración de la aplicación y rotarla cada mes","Agregar a la lista del firewall del recurso todas las IP salientes de App Service y mantener el acceso público habilitado","Guardar la clave en Azure Key Vault y leerla al iniciar la aplicación"],
  "La identidad administrada con RBAC elimina las claves (autenticación sin claves): para llamar a un modelo implementado en un recurso de Foundry, el rol de datos de menor privilegio es Foundry User en el recurso (antes llamado Azure AI User). Según la documentación de Foundry, no se deben usar los roles cuyo nombre empieza por «Cognitive Services» en escenarios de Foundry. El punto de conexión privado más el acceso público deshabilitado limitan el tráfico a la red virtual. Una clave en la configuración o incluso en Key Vault sigue siendo un secreto compartido que se puede robar, y las IP de App Service pueden compartirse con otros clientes."),
q(PLAN,"Una empresa tiene dos cargas con el mismo modelo: (1) un chat de atención con picos y requisito de latencia previsible, y (2) un proceso nocturno que resume 2 millones de documentos, sin urgencia (puede tardar hasta un día) y con el costo como prioridad. ¿Qué diseño de implementación recomienda?",
  "Capacidad aprovisionada (PTU) para el chat y una implementación por lotes global (Global Batch) para el resumen nocturno",
  ["Una sola implementación Standard para ambas cargas","Capacidad aprovisionada para ambas cargas","Global Batch para el chat y Standard para el proceso nocturno"],
  "La capacidad aprovisionada reserva rendimiento con latencia previsible para cargas interactivas. Las implementaciones por lotes globales procesan solicitudes de forma asíncrona (objetivo de 24 horas) con un descuento significativo, ideal para trabajo no urgente. El chat no puede esperar horas, y aprovisionar capacidad para un proceso nocturno es caro."),
q(PLAN,"Una aplicación recibe errores HTTP 429 del modelo en las horas pico, aunque el uso medio diario está por debajo de la cuota. El equipo no puede rediseñar la aplicación esta semana. ¿Qué combinación de medidas es más adecuada? (Seleccione dos.)",
  ["Implementar reintentos con retroceso exponencial respetando el encabezado Retry-After","Solicitar un aumento de cuota o repartir la carga entre varias implementaciones o regiones mediante un balanceador, como Azure API Management"],
  ["Subir max_tokens para que las respuestas terminen antes","Desactivar el filtro de contenido para reducir la latencia","Consultar el estado cada 100 ms hasta que haya capacidad"],
  "El 429 indica que se superó el límite de tokens o solicitudes por minuto en un periodo corto. Los reintentos con backoff suavizan los picos y más cuota o más implementaciones aumentan la capacidad. Subir max_tokens consume más cuota; quitar el filtro no la libera, y sondear sin espera empeora la saturación."),
q(PLAN,"Una aseguradora europea debe garantizar que los prompts y respuestas se procesen dentro de la Unión Europea por normativa. Quiere el mejor aprovechamiento de capacidad posible sin salir de esa frontera. ¿Qué tipo de implementación elige?",
  "Una implementación de zona de datos (Data Zone Standard) de la UE",
  ["Una implementación Global Standard","Una implementación Global Batch","Una implementación Standard en una región de Estados Unidos"],
  "Las implementaciones globales pueden procesar los datos en cualquier región de Azure. Las de zona de datos (DataZone) mantienen el procesamiento dentro de la zona (UE o EE. UU.) y aprovechan más capacidad que una implementación regional."),
o(PLAN,"Ordene los pasos de una canalización de CI/CD que promueve un agente de Foundry de desarrollo a producción solo si no empeora la calidad.",
  ["Un cambio en el prompt o en la configuración del agente se fusiona en el repositorio","La canalización despliega con infraestructura como código (por ejemplo, Bicep) un proyecto de pruebas y la versión candidata del agente","Se ejecuta una evaluación sobre un conjunto de datos de referencia (fundamentación, relevancia, seguridad)","Si las puntuaciones cumplen los umbrales definidos, se aprueba la promoción; si no, la canalización falla","Se despliega la misma definición en producción y se activa la supervisión"],
  "Una puerta de calidad automatizada evita que una regresión llegue a producción: la evaluación usa el mismo conjunto de datos en cada versión para poder compararlas, y el despliegue en producción reutiliza la misma definición de infraestructura."),
q(PLAN,"Varios equipos comparten un recurso de modelos y la factura creció sin explicación. Finanzas quiere saber el consumo de tokens por equipo y poner un límite por equipo, sin modificar cada aplicación. ¿Qué solución propone?",
  "Poner Azure API Management delante del modelo como puerta de enlace de IA, con métricas de tokens por suscripción o equipo y una directiva de límite de tokens",
  ["Pedir a cada equipo que registre manualmente su consumo en una hoja de cálculo","Usar un único recurso por equipo con la clave de API compartida","Reducir la cuota del modelo a la mitad"],
  "Una puerta de enlace como API Management centraliza el acceso, emite métricas de tokens por cliente y aplica límites con directivas, sin cambiar la lógica de cada aplicación. Reducir la cuota afecta a todos por igual y no identifica quién consume."),
q(PLAN,"Un asistente RAG en producción funcionó bien al lanzarse, pero los usuarios reportan respuestas cada vez menos fundamentadas porque el contenido de la base documental cambia. ¿Qué enfoque de supervisión detecta la degradación a tiempo?",
  "Habilitar el seguimiento (tracing) con Application Insights y ejecutar evaluaciones continuas de fundamentación y relevancia sobre una muestra de trazas de producción, con alertas ante caídas",
  ["Revisar solo la latencia media y el uso de CPU","Esperar a que los usuarios abran tickets","Medir la fluidez de las respuestas, que no depende de los documentos"],
  "La calidad de un RAG se degrada por deriva de datos o de consultas, no por la infraestructura. Evaluar muestras reales de forma continua con métricas de fundamentación y relevancia y alertar ante caídas permite reaccionar antes que los usuarios."),
q(PLAN,"Una búsqueda de Azure AI Search ingiere documentos de una cuenta de almacenamiento que no permite acceso público. Los nuevos documentos dejan de aparecer en los resultados desde hace dos días y nadie recibió un error en la aplicación. ¿Qué haría primero?",
  "Revisar el estado y los errores de ejecución del indexador (y los registros de diagnóstico del servicio de búsqueda en Azure Monitor) y comprobar el acceso privado del indexador al almacenamiento",
  ["Aumentar la temperatura del modelo","Recrear el modelo de embeddings","Cambiar el perfil de puntuación"],
  "Si el contenido nuevo no aparece, el problema suele estar en la ingesta: el indexador falla o no puede llegar al almacenamiento (por ejemplo, falta un vínculo privado compartido o la identidad administrada del servicio de búsqueda no tiene rol de lector). El estado del indexador y los registros indican la causa exacta."),
q(PLAN,"Un asistente interno de RR. HH. debe: (a) bloquear intentos de jailbreak, (b) evitar que genere texto protegido por derechos de autor y (c) reducir las respuestas no respaldadas por los documentos recuperados. ¿Qué tres controles de Azure AI Content Safety/Foundry configura? (Seleccione tres.)",
  ["Prompt Shields","Detección de material protegido","Detección de fundamentación (groundedness detection)"],
  ["Anonimización de PII con Azure AI Language","Una lista de bloqueo con las 100 palabras más ofensivas","Un modelo de visión para clasificar imágenes"],
  "Prompt Shields cubre jailbreak y ataques indirectos, la detección de material protegido señala texto copiado, y la detección de fundamentación compara la respuesta con las fuentes. La anonimización de PII, las listas de bloqueo y la visión resuelven otros problemas distintos."),
q(PLAN,"Un agente de operaciones puede ejecutar la herramienta «eliminar_cliente». La política exige que la acción nunca ocurra sin que un responsable la revise, y que cada decisión quede auditada. ¿Qué diseño cumple ambos requisitos?",
  "Exigir aprobación humana antes de ejecutar la herramienta destructiva, dar al agente una identidad con el mínimo privilegio y registrar las trazas de cada llamada con quién aprobó",
  ["Pedirle al modelo en el prompt que «tenga cuidado» antes de eliminar","Dar al agente permisos de propietario para que no falle","Registrar solo la respuesta final al usuario"],
  "Las acciones irreversibles requieren un control determinista fuera del modelo (aprobación humana) y permisos acotados, no una instrucción en el prompt. El registro de trazas con las llamadas a herramientas y las aprobaciones permite la auditoría."),
q(PLAN,"Un regulador pide demostrar, para cualquier respuesta emitida por un asistente RAG, qué fragmentos de qué documentos la respaldaron. ¿Qué diseño lo permite?",
  "Guardar en las trazas, junto con cada respuesta, los identificadores y versiones de los documentos recuperados y las citas devueltas, con retención configurada en Log Analytics",
  ["Guardar solo el prompt del usuario","Guardar únicamente la puntuación de fluidez","Confiar en que el modelo recuerde sus fuentes"],
  "La trazabilidad exige registrar la evidencia usada en cada respuesta (procedencia): documentos, versiones y citas. El modelo no conserva memoria de fuentes entre llamadas."),
# ================= IA GENERATIVA Y AGENTES =================
q(GEN,"Un asistente RAG responde sobre políticas internas. Requisitos: cada usuario solo debe ver contenido de los grupos a los que pertenece, las respuestas deben incluir citas, y los códigos de producto (por ejemplo, «XK-4471-B») deben encontrarse con exactitud. ¿Qué diseño en Azure AI Search cumple todos los requisitos? (Seleccione tres.)",
  ["Guardar en cada documento (o fragmento) los identificadores de grupo y aplicar un filtro con los grupos del usuario autenticado en cada consulta","Usar búsqueda híbrida (palabras clave más vectores) con el clasificador semántico","Devolver con cada fragmento el título y la URL del documento para que el modelo los cite"],
  ["Usar solo búsqueda vectorial y confiar en el prompt del sistema para ocultar documentos no permitidos","Crear un índice único sin filtros y filtrar los resultados en la interfaz del usuario","Aumentar la temperatura para que el modelo recuerde mejor los códigos"],
  "El filtrado por seguridad debe aplicarse en el servidor de búsqueda con la identidad del usuario (el prompt no es un control de acceso). La búsqueda híbrida combina la coincidencia exacta de BM25 para los códigos con la similitud vectorial, y el clasificador mejora el orden. Para citar hay que devolver metadatos de origen."),
q(GEN,"Un asistente RAG sobre manuales técnicos responde mal preguntas cuya respuesta depende de una sección y de la tabla anterior. Los fragmentos actuales son de 200 tokens fijos, sin solapamiento. ¿Qué cambio mejora más la recuperación?",
  "Dividir por estructura (títulos y secciones) con un tamaño mayor y algo de solapamiento, y conservar el título de la sección en cada fragmento",
  ["Reducir los fragmentos a 50 tokens","Aumentar la temperatura del modelo","Eliminar los metadatos del índice"],
  "Cortar por tamaño fijo separa contexto relacionado. Dividir por secciones, con solapamiento y encabezados como contexto, hace que cada fragmento sea autosuficiente. Los fragmentos aún más pequeños empeoran el problema y la temperatura no afecta a la recuperación."),
q(GEN,"Un agente de atención al cliente debe (1) seguir el hilo de la conversación actual y (2) recordar, en sesiones futuras, que el cliente prefiere factura electrónica y habla portugués. ¿Qué diseño es el adecuado?",
  "Usar el hilo (thread) para la conversación en curso y guardar las preferencias en un almacén de memoria a largo plazo asociado al ID de cliente, que el agente consulta al iniciar sesión",
  ["Guardar todo en el prompt del sistema","Crear un hilo nuevo en cada mensaje","Pedir al modelo que memorice las preferencias en la siguiente respuesta"],
  "El hilo mantiene el estado de una conversación. La memoria entre sesiones requiere persistencia externa (un almacén de memoria o vectorial, o una base de datos) identificada por cliente y consultada por el agente. El modelo no retiene datos entre llamadas por sí mismo."),
q(GEN,"Un agente con ocho herramientas de nombres parecidos («buscar_pedido», «consultar_pedido», «estado_pedido») elige a menudo la herramienta equivocada o inventa argumentos. ¿Qué mejoras aplica primero? (Seleccione tres.)",
  ["Diferenciar nombres y descripciones, indicando cuándo usar cada herramienta y cuándo no","Definir esquemas JSON estrictos con parámetros obligatorios y valores enumerados","Fusionar o eliminar herramientas que se solapan"],
  ["Aumentar la temperatura para explorar más opciones","Ocultar las descripciones para ahorrar tokens","Pasar a un modelo más pequeño sin cambiar nada más"],
  "El modelo elige herramientas según sus nombres, descripciones y esquemas: si son ambiguos, las llamadas fallan. Reducir el solapamiento y restringir los parámetros mejora la precisión de las llamadas. Más temperatura aumenta la variabilidad, y menos descripción empeora la selección."),
q(GEN,"Una solución de soporte tiene agentes especializados de facturación, técnico y legal. Una consulta puede tener partes independientes (por ejemplo, un cargo duplicado y un problema de conexión) y la respuesta final debe ser coherente. ¿Qué patrón elige?",
  "Un agente orquestador que descompone la consulta, delega en los agentes especializados (en paralelo si no dependen entre sí) y consolida la respuesta",
  ["Un único agente con todas las herramientas y un prompt de 20 000 tokens","Una cadena lineal fija en la que todos los agentes ven siempre la consulta completa","Enrutar toda consulta únicamente por palabras clave y responder con el primer agente"],
  "El patrón orquestador-especialistas permite dividir tareas, ejecutar partes independientes en paralelo y unificar el resultado. La cadena fija y el enrutamiento por palabras clave no manejan consultas con varias intenciones."),
q(GEN,"Un agente de compras puede crear órdenes de pago mediante una herramienta MCP. La política exige aprobación humana de cada orden, sin bloquear las consultas de solo lectura. ¿Qué configura?",
  "Exigir aprobación para las llamadas a la herramienta que crea órdenes (la aplicación muestra la solicitud y reenvía la decisión) y dejar las herramientas de lectura sin aprobación",
  ["Aprobar automáticamente todas las llamadas para evitar demoras","Quitar la herramienta y pedir al usuario que cree las órdenes a mano","Pedir al modelo que se pregunte a sí mismo si debe pagar"],
  "El control de aprobación debe ser determinista y estar en la herramienta de escritura, no en el criterio del modelo. Aplicarlo selectivamente mantiene la fluidez de las consultas de lectura."),
q(GEN,"Un agente en producción es lento a veces. Necesita ver, por solicitud, el desglose de latencia por llamada al modelo y por herramienta, los tokens consumidos y las señales de seguridad. ¿Qué configura?",
  "Habilitar el seguimiento con OpenTelemetry hacia Application Insights desde el proyecto de Foundry y analizar las trazas",
  ["Aumentar la cuota de tokens","Registrar solo el texto de la respuesta final","Reiniciar el agente cada hora"],
  "Las trazas (spans) de cada llamada al modelo y a herramientas, con tokens y latencia, permiten localizar cuellos de botella. Foundry se integra con OpenTelemetry y Application Insights para esto."),
o(GEN,"Ordene el bucle de autocrítica de un agente que redacta resúmenes legales.",
  ["Generar un borrador a partir del documento y las instrucciones","Evaluar el borrador con una rúbrica (por ejemplo, otro prompt o modelo evaluador) que lista errores y citas faltantes","Revisar el borrador usando la crítica para corregir solo lo señalado","Comprobar el criterio de parada (rúbrica satisfecha o número máximo de iteraciones)","Entregar la versión final y registrar la traza de las iteraciones"],
  "Un bucle de reflexión necesita un criterio de salida y un límite de iteraciones para evitar bucles infinitos y costos descontrolados. Registrar las iteraciones facilita la evaluación posterior."),
q(GEN,"Una aplicación tiene dos tareas con el mismo modelo: (1) extraer campos de contratos hacia un esquema fijo y (2) redactar variantes creativas de un eslogan. ¿Qué configuración es la más adecuada?",
  "Para la extracción: temperatura baja (o 0) y salidas estructuradas con un esquema JSON; para el eslogan: temperatura más alta",
  ["Temperatura alta en ambas para obtener más variedad","Temperatura 0 y max_tokens 1 en ambas","Pedir «responde en JSON» en el prompt y confiar en que el modelo cumpla el formato"],
  "La extracción requiere resultados deterministas y válidos, y las salidas estructuradas garantizan que se respete el esquema. La creatividad se favorece con más temperatura. Pedir JSON solo en el prompt no garantiza el formato."),
q(GEN,"Un asistente de cotizaciones debe calcular totales con descuentos escalonados y el modelo comete errores aritméticos ocasionales. ¿Cuál es la mejor corrección?",
  "Definir una herramienta (función) de cálculo de precios que ejecute la lógica de forma determinista y que el modelo solo la invoque con los parámetros",
  ["Pedirle al modelo que «piense paso a paso» y confiar en el resultado","Aumentar la temperatura","Escribir las tarifas completas en el prompt y pedir el cálculo mental"],
  "Las reglas exactas deben ejecutarse en código. El modelo decide cuándo y con qué argumentos llamar a la herramienta, pero no debe «hacer la cuenta». Es el patrón híbrido modelo más motor de reglas."),
q(GEN,"Un equipo quiere analizar los errores de un agente con trazas de producción: ¿eligió la herramienta correcta?, ¿entendió lo que pedía el usuario?, ¿siguió sus instrucciones? ¿Qué evaluadores de agentes usa? (Seleccione tres.)",
  ["Exactitud de la llamada a herramientas (Tool Call Accuracy)","Resolución de la intención (Intent Resolution)","Adherencia a la tarea (Task Adherence)"],
  ["Métricas de similitud de texto como BLEU contra una respuesta de referencia única","Fluidez únicamente","Latencia del primer token"],
  "Los evaluadores de agentes miden la calidad del comportamiento del agente: si entiende la intención, si elige y parametriza bien las herramientas y si sigue las instrucciones. BLEU y fluidez no dicen si el agente actuó bien."),
q(GEN,"Una aplicación web debe conectarse a un proyecto de Foundry sin secretos en el código, tanto en desarrollo local como en producción en Azure. ¿Qué configuración usa?",
  "El punto de conexión del proyecto junto con DefaultAzureCredential, usando la sesión de Azure CLI en local y la identidad administrada en Azure",
  ["La clave de API del recurso en una variable del código","Una cadena de conexión con la clave codificada en Base64 en el repositorio","Un token que no caduca guardado en un archivo de texto"],
  "DefaultAzureCredential prueba varias fuentes de credenciales en orden, por lo que el mismo código funciona en el portátil del desarrollador y en producción con identidad administrada, sin secretos."),
q(GEN,"Para decidir si una nueva versión de un asistente RAG reduce las respuestas inventadas, el equipo prepara un conjunto de preguntas con contexto y respuesta esperada. ¿Qué evaluadores usa? (Seleccione dos.)",
  ["Fundamentación (Groundedness), para comprobar que la respuesta se apoya en el contexto recuperado","Relevancia, para comprobar que la respuesta atiende a la pregunta"],
  ["Coherencia, porque mide si hay hechos inventados","Fluidez, porque detecta alucinaciones"],
  "Las alucinaciones se detectan comparando la respuesta con el contexto (fundamentación). La relevancia comprueba que se responde lo preguntado. Coherencia y fluidez miden la calidad lingüística, no la veracidad."),
# ================= VISIÓN =================
q(VIS,"Una tienda en línea necesita cambiar solo el fondo de miles de fotos de producto por un fondo blanco, sin alterar el producto. ¿Qué flujo usa?",
  "Edición de imágenes con máscara (inpainting): enviar la imagen original, una máscara de la zona a modificar y un prompt describiendo el nuevo fondo",
  ["Generar una imagen nueva desde cero con el nombre del producto","Pedir a un modelo de lenguaje que describa la imagen","Reducir la resolución de la imagen"],
  "La edición con máscara limita el cambio a la región seleccionada y conserva el resto de píxeles. Generar desde cero cambiaría el producto."),
q(VIS,"Un sitio de noticias debe generar texto alternativo para sus imágenes conforme a las pautas de accesibilidad: breve para el atributo alt y, aparte, una descripción extendida para gráficos complejos. ¿Cómo lo implementa?",
  "Con un modelo multimodal y dos instrucciones distintas: un alt conciso que transmita la función o el contenido esencial, y una descripción detallada separada para las imágenes complejas",
  ["Usar el nombre del archivo como alt","Generar un único párrafo largo y usarlo como alt en todas las imágenes","Dejar el alt vacío en las imágenes con texto"],
  "Las pautas distinguen un alt corto (lo esencial) de descripciones largas para imágenes complejas. Dos instrucciones permiten controlar la longitud y el nivel de detalle."),
q(VIS,"Un almacén graba horas de video y quiere localizar los segmentos en los que una carretilla entra en una zona restringida, con un resumen estructurado por segmento (hora, zona, descripción). ¿Qué solución propone?",
  "Un analizador de video de Content Understanding con un esquema de campos (hora, zona, descripción) que segmenta el video y devuelve resultados estructurados",
  ["Un modelo de lenguaje sin acceso al video","Azure AI Language para analizar el sentimiento del video","Una transcripción de voz a texto del video"],
  "Los analizadores de video de Content Understanding procesan el video por segmentos y extraen los campos definidos en el esquema, lo que permite búsquedas y análisis posteriores."),
q(VIS,"Una aplicación genera imágenes de marketing con IA. La política de marca exige: (1) aplicar una marca de agua a toda imagen generada, (2) marcar imágenes que muestren símbolos prohibidos. ¿Qué diseño cumple ambos requisitos?",
  "Aplicar la marca de agua en un paso posterior determinista del flujo y evaluar cada imagen con un analizador de visión que devuelva un campo booleano de símbolo prohibido para bloquearla o enviarla a revisión",
  ["Pedirle al modelo de imágenes que «recuerde» poner la marca de agua","Revisar manualmente una de cada cien imágenes","Aplicar solo el filtro de violencia, que cubre cualquier política de marca"],
  "Las reglas de marca son requisitos duros: se aplican con código en el flujo (marca de agua) y con una verificación automática. No se puede confiar en que el modelo de generación cumpla las reglas por indicación."),
q(VIS,"Una aplicación de inspección necesita saber dónde está cada casco en una foto de obra para dibujar un recuadro y contar cuántos hay. ¿Qué capacidad necesita?",
  "Detección de objetos o localización de regiones que devuelva cuadros delimitadores (bounding boxes)",
  ["Solo un pie de foto (caption) de la imagen","Un resumen de texto de la imagen","Reconocimiento de voz"],
  "Un caption describe la escena en texto, pero no da posiciones. Para dibujar recuadros y contar objetos se necesita detección o localización con coordenadas."),
# ================= TEXTO Y VOZ =================
q(TXT,"Un equipo procesa correos de soporte para obtener cliente, producto, problema y urgencia en un JSON con un esquema fijo que consume otro sistema. A veces el modelo añade texto fuera del JSON o cambia el nombre de un campo. ¿Qué es lo más robusto?",
  "Usar salidas estructuradas con un esquema JSON (modo estricto) y validar el resultado en la aplicación",
  ["Añadir al prompt «responde solo con JSON, por favor»","Aumentar la temperatura para variar el formato","Extraer el JSON con una expresión regular"],
  "Las salidas estructuradas restringen la generación al esquema, evitando campos faltantes o texto extra. Pedirlo en el prompt reduce errores, pero no los elimina."),
q(TXT,"Una empresa analiza reseñas de clientes: quiere sentimiento por oración y por aspecto (por ejemplo, «envío» o «precio»), y eliminar datos personales antes de guardar el texto. ¿Qué combinación usa?",
  "Azure AI Language: análisis de sentimiento con minería de opiniones para los aspectos, y detección y redacción de PII antes de almacenar el texto",
  ["Solo traducción automática","Reconocimiento de voz","Un modelo de visión para detectar nombres en las reseñas"],
  "La minería de opiniones asocia sentimiento con aspectos concretos. Como se deben proteger los datos personales, la redacción de PII debe ocurrir antes de guardar el texto."),
q(TXT,"Un despacho traduce contratos al inglés y exige que ciertos términos (nombres de producto y expresiones jurídicas) se traduzcan siempre de una forma fija o no se traduzcan. ¿Qué enfoque es el más adecuado?",
  "Azure Translator con un glosario o diccionario dinámico que fije la traducción de esos términos",
  ["Pedir al modelo «traduce bien» y revisar a mano","Traducir dos veces y quedarse con la más corta","Cambiar al idioma de origen"],
  "Un glosario o diccionario dinámico impone una traducción determinada para términos específicos, algo que no se garantiza con una traducción libre."),
q(TXT,"Un centro de llamadas usa reconocimiento de voz en vivo, pero falla con nombres de productos propios («Zentrix Pro 5») y siglas internas. Necesita una mejora rápida y barata antes de plantearse entrenar un modelo. ¿Qué hace primero?",
  "Agregar una lista de frases (phrase list) con esos términos al reconocimiento y, si no basta, entrenar un modelo de voz personalizado con texto y audio del dominio",
  ["Entrenar un modelo desde cero con 10 000 horas de audio","Cambiar a texto a voz","Desactivar la detección de idioma"],
  "La lista de frases sesga el reconocimiento hacia vocabulario específico sin entrenamiento. Si no es suficiente, Custom Speech permite adaptar el modelo con datos del dominio."),
q(TXT,"Una aplicación debe evaluar el tono emocional (enojo, ironía) de las llamadas de clientes, algo que se pierde en la transcripción. ¿Qué enfoque conviene?",
  "Enviar el audio directamente a un modelo multimodal con entrada de audio, que pueda razonar sobre la entonación además del contenido",
  ["Transcribir con voz a texto y analizar solo el texto","Traducir la llamada al inglés","Medir solo la duración de la llamada"],
  "La transcripción elimina señales como el tono, el volumen o la ironía hablada. Un modelo con entrada de audio puede razonar sobre ellas."),
# ================= EXTRACCIÓN DE INFORMACIÓN =================
q(EXT,"Una empresa quiere indexar para RAG miles de PDF escaneados con tablas y encabezados. Las búsquedas actuales fallan porque el texto extraído mezcla columnas y pierde tablas. ¿Qué mejora más la ingesta?",
  "Procesar los documentos con OCR y análisis de diseño (Document Intelligence Layout o Content Understanding) para producir Markdown que conserve tablas y estructura, y fragmentar por encabezados",
  ["Convertir cada página en una sola cadena de texto sin formato","Reducir la resolución de los escaneos","Indexar solo los títulos"],
  "El análisis de diseño reconoce el orden de lectura, las tablas y los encabezados, y los devuelve como Markdown limpio para dividir con sentido. El texto plano pierde esa estructura."),
q(EXT,"Un índice de Azure AI Search usa vectorización con un modelo de embeddings. El equipo cambia a un modelo de embeddings distinto en la aplicación para vectorizar las consultas, sin tocar el índice, y la relevancia se desploma. ¿Por qué ocurre y qué corrige?",
  "Los vectores de consulta y los del índice ya no se generaron con el mismo modelo; hay que volver a vectorizar el índice con el modelo nuevo (o volver al anterior) y ajustar las dimensiones del campo",
  ["El clasificador semántico se desactiva automáticamente; basta reactivarlo","La búsqueda vectorial no admite cambiar de modelo bajo ninguna circunstancia","Hay que aumentar la temperatura del modelo de chat"],
  "Los embeddings de modelos distintos no son comparables. Consulta y documentos deben vectorizarse con el mismo modelo (y la misma dimensión); si se cambia, se reindexa."),
q(EXT,"En un catálogo, los usuarios buscan códigos exactos como «XK-4471-B» y también frases como «sensor que resiste el agua». La búsqueda solo vectorial falla con los códigos. ¿Qué configura?",
  "Búsqueda híbrida (BM25 más vectores) con fusión de rangos y, opcionalmente, el clasificador semántico",
  ["Solo búsqueda por palabras clave sin vectores","Aumentar el número de dimensiones del embedding","Eliminar el campo del código del índice"],
  "BM25 es excelente para coincidencias exactas de identificadores y los vectores para el significado. La búsqueda híbrida combina ambos resultados (por ejemplo, con Reciprocal Rank Fusion)."),
q(EXT,"Un equipo debe extraer campos de facturas estándar (proveedor, total, fecha) y, además, un caso complejo: comparar una orden de compra, una factura y un albarán de entrega para detectar discrepancias con una tabla de referencia de precios. ¿Qué configuración de Content Understanding usa?",
  "Un analizador de tarea única para la extracción estándar de campos y un analizador en modo avanzado (pro mode) para el razonamiento entre varios documentos con datos de referencia",
  ["Un analizador de tarea única para ambos casos","Solo un modelo de lenguaje sin analizadores","Reconocimiento de voz para leer los documentos"],
  "Los analizadores de tarea única cubren la extracción de campos predecible. El modo avanzado permite razonamiento de varios pasos sobre varias entradas y usar información de referencia, como comparar documentos."),
q(EXT,"Una aseguradora recibe un formulario propio que los modelos prefabricados de facturas y recibos no reconocen bien. Necesita extraer 12 campos específicos con trazabilidad al texto de origen. ¿Qué hace?",
  "Definir un analizador o modelo personalizado con el esquema de esos 12 campos (con ejemplos etiquetados si es necesario) y revisar la puntuación de confianza de cada campo",
  ["Usar el modelo de facturas aunque no coincida","Procesar solo la primera página","Pedir al usuario que reescriba el formulario"],
  "Cuando los modelos prefabricados no encajan, un esquema o modelo personalizado define exactamente los campos a extraer. La confianza por campo permite enviar a revisión los casos dudosos."),
q(EXT,"Una empresa ya tiene un índice de Azure AI Search con 5 millones de documentos y control de acceso por grupos, y quiere que su agente de Foundry responda con ese contenido. ¿Cuál es la integración más adecuada?",
  "Conectar el índice existente al agente como herramienta de Azure AI Search mediante una conexión del proyecto, en lugar de volver a cargar los archivos en un almacén de vectores nuevo",
  ["Exportar los 5 millones de documentos y subirlos como archivos al agente","Pegar los documentos en las instrucciones del sistema","Crear un agente por cada documento"],
  "La herramienta de Azure AI Search reutiliza el índice y sus capacidades (híbrida, semántica, filtros) sin duplicar datos. Un almacén de vectores del agente es más adecuado para conjuntos pequeños de archivos propios del agente."),

]
# ================= TEMAS NUEVOS (roles actuales de Foundry, API de Responses, recuperación agéntica) =================
QS+=[
q(PLAN,"Una aplicación de ventas solo debe invocar un agente ya publicado en un proyecto de Foundry. No debe poder crear, modificar ni eliminar agentes ni leer otros recursos del proyecto. ¿Qué rol asigna a su identidad administrada?",
  "Foundry Agent Consumer",["Foundry User","Foundry Account Owner","Contributor"],
  "Foundry Agent Consumer es el rol de menor privilegio para principales que solo interactúan con los endpoints de los agentes. Foundry User además permite construir y desarrollar en el proyecto, Foundry Account Owner administra cuentas y proyectos, y Contributor es un rol genérico de administración sin acceso a las acciones de datos de los agentes."),
q(PLAN,"Una responsable técnica debe poder crear proyectos en el recurso de Foundry, desarrollar en ellos, publicar agentes y asignar el rol Foundry User a su equipo, sin ser propietaria de la suscripción. ¿Cuál es el rol de Foundry que cubre estas tareas con el menor privilegio?",
  "Foundry Project Manager sobre el recurso de Foundry",["Foundry Agent Consumer","Reader","Foundry Account Owner"],
  "Foundry Project Manager permite gestionar proyectos, desarrollar con ellos, publicar agentes y asignar el rol Foundry User a otros usuarios. Foundry Account Owner administra cuentas pero no incluye las acciones para desarrollar ni publicar agentes, y Agent Consumer o Reader no permiten gestionar nada."),
q(GEN,"Un equipo mantiene una aplicación creada con la API de Assistants de Azure OpenAI (hilos y ejecuciones). Microsoft anunció que esa API está obsoleta y que se retira. ¿Qué plan de migración es el correcto?",
  "Migrar a Microsoft Foundry Agent Service, basado en la API de Responses, que conserva la identidad, la gobernanza y la observabilidad",
  ["Mantener el código sin cambios, porque las API de Azure OpenAI nunca se retiran","Volver a la API de Completions heredada, que admite herramientas de agentes","Duplicar la aplicación en otra región con la misma API"],
  "La API de Assistants está obsoleta y su retirada estaba anunciada para el 26 de agosto de 2026. Para agentes se recomienda Foundry Agent Service; si solo se necesita inferencia, la API de Responses. Cambiar de región o de API heredada no soluciona la retirada."),
q(EXT,"Un copiloto de investigación recibe preguntas con varias peticiones a la vez («compara las garantías de los modelos X e Y y dime cuál tiene soporte en México»), que además dependen de turnos anteriores. Hoy una sola consulta híbrida devuelve resultados incompletos. ¿Qué capacidad de Azure AI Search (Foundry IQ) lo resuelve y qué compromiso tiene?",
  "La recuperación agéntica sobre una base de conocimiento: un modelo divide la consulta en subconsultas que se ejecutan en paralelo con reclasificación semántica, usando el historial del chat; a cambio añade latencia",
  ["Aumentar el valor de top-k de la consulta híbrida, sin latencia adicional","Una consulta vectorial con un umbral de similitud más alto","Un perfil de puntuación que priorice los documentos recientes"],
  "La recuperación agéntica está pensada para consultas complejas, con varias peticiones o dependientes del contexto: planifica subconsultas, las ejecuta en paralelo, las reordena semánticamente y combina los resultados. Es más lenta que una consulta única, por eso no se usa en toda búsqueda simple."),
q(EXT,"Un chat de preguntas frecuentes sencillo y de alto tráfico debe responder con la menor latencia y costo posibles, pero el equipo quiere reutilizar la misma base de conocimiento que usa un copiloto complejo con recuperación agéntica. ¿Qué configura?",
  "Un esfuerzo de razonamiento mínimo (minimal) en la recuperación, que omite la planificación con modelo y busca directamente en las fuentes",
  ["El esfuerzo más alto, para obtener siempre los mejores resultados","Crear una segunda base de conocimiento con otro modelo de lenguaje para cada pregunta","Desactivar el índice de búsqueda"],
  "El nivel de esfuerzo de razonamiento controla cuánta planificación con modelo se hace. El nivel mínimo prescinde de la planificación y reduce latencia y costo, adecuado para consultas simples; los niveles más altos son para preguntas complejas."),
]
# ================= ESTUDIOS DE CASO =================
CASO1="""CASO 1: Tailwind Outfitters (comercio minorista)

Entorno
- Proyecto de Microsoft Foundry «Proyecto1» en una región de la UE.
- El agente «SoporteBot» atiende por chat consultas de clientes sobre los productos de la empresa.
- Las fichas de producto (PDF, con imágenes que incluyen texto) están en una cuenta de Azure Blob Storage.

Problemas
- SoporteBot solo tiene conocimiento general y no usa las fichas de producto.

Requisitos técnicos
- El modelo debe escalar de forma dinámica con tráfico variable, sin capacidad reservada.
- La versión del modelo debe mantenerse estable.
- Los datos procesados deben permanecer en la UE.
- Las fichas deben indexarse para búsqueda semántica y vectorial.

Seguridad y cumplimiento
- No se permiten claves de API; los desarrolladores se autentican con Microsoft Entra.
- Se aplica el mínimo privilegio. El grupo SG_Dev construye y prueba agentes. El grupo SG_QA solo invoca al agente publicado y revisa sus respuestas.
- SoporteBot nunca debe revelar datos de clientes, aunque se suba por error un documento con esos datos al repositorio de fichas.
- Las imágenes de las fichas pueden contener instrucciones maliciosas ocultas.

Negocio
- Cada usuario debe tener una experiencia personalizada: recordar contexto e información de sus interacciones anteriores.
- SoporteBot solo debe responder sobre los productos de la empresa."""
C1="Caso de estudio 1: Tailwind Outfitters (agente de soporte con RAG)"
C2="Caso de estudio 2: Helios Energía (facturas, contratos y búsqueda)"
QS+=[
q(C1,"Caso 1. Debe configurar la implementación del modelo de SoporteBot para cumplir los requisitos técnicos. ¿Qué configura?",
  "Una implementación Data Zone Standard de la UE con la actualización automática de versión desactivada (versión fija)",
  ["Una implementación Global Standard con actualización automática a la versión predeterminada","Capacidad aprovisionada (PTU) regional en la UE","Una implementación Global Batch en la UE"],
  "Data Zone Standard mantiene el procesamiento dentro de la UE y es de pago por uso, por lo que escala con el tráfico sin reservar capacidad. Desactivar la actualización automática fija la versión. Global Standard puede procesar fuera de la UE, la capacidad aprovisionada es capacidad reservada y Batch es asíncrono, no apto para chat.",CASO1),
q(C1,"Caso 1. Debe asignar el acceso a Proyecto1 respetando el mínimo privilegio. ¿Qué asignaciones de roles configura?",
  "Foundry User para SG_Dev sobre el proyecto y Foundry Agent Consumer para SG_QA sobre el proyecto",
  ["Foundry Owner para ambos grupos sobre el recurso","Contributor para SG_Dev y Reader para SG_QA sobre la suscripción","Azure AI Developer para SG_Dev y Cognitive Services User para SG_QA"],
  "Foundry User es el rol de menor privilegio para construir y probar agentes, y Foundry Agent Consumer permite solo interactuar con los endpoints de agentes, que es lo que hace SG_QA. Foundry Owner es excesivo, los roles genéricos de suscripción no dan las acciones de datos, y la documentación indica no usar Azure AI Developer (ligado a hubs y Machine Learning) ni los roles «Cognitive Services» en escenarios de Foundry.",CASO1),
q(C1,"Caso 1. Debe implementar el indexado de las fichas para que SoporteBot las use. ¿Qué solución propone?",
  "Un indexador de Azure AI Search sobre el contenedor de Blob con un conjunto de habilidades que extraiga el texto (incluido OCR de las imágenes), lo divida en fragmentos y genere embeddings, con un índice con campos vectoriales y configuración semántica conectado al agente como herramienta",
  ["Pegar el texto de los PDF en las instrucciones del sistema","Ajustar el modelo con las fichas para que las memorice","Subir los PDF al hilo de cada conversación"],
  "El requisito pide un canal de indexado con búsqueda semántica y vectorial, y las fichas contienen texto en imágenes, lo que exige OCR. El índice de búsqueda se conecta como herramienta del agente para recuperar fragmentos al responder. Meter los PDF en las instrucciones, ajustar el modelo o subirlos a cada hilo no escala ni mantiene el contenido actualizado.",CASO1),
q(C1,"Caso 1. Debe cumplir los requisitos de seguridad sobre datos de clientes, instrucciones ocultas y alcance de las respuestas. ¿Qué tres controles configura? (Seleccione tres.)",
  ["Analizar con Prompt Shields el texto extraído de documentos e imágenes antes de pasarlo al modelo y tratar el contenido recuperado como datos no confiables","Detectar y excluir o redactar los datos personales (PII) durante la ingesta, y filtrar PII en las respuestas","Definir en las instrucciones del sistema que solo responda sobre productos de la empresa y rechazar el resto, y comprobarlo con evaluaciones"],
  ["Confiar en que el modelo ignore por sí solo las instrucciones que aparezcan en las imágenes","Dar al agente acceso de lectura a todo el almacenamiento para que encuentre más información","Desactivar los filtros de contenido para evitar falsos positivos"],
  "La inyección indirecta llega dentro del contenido recuperado (incluido el texto de las imágenes): se debe analizar y tratar como no confiable. Un documento con datos de clientes colado por error se contiene con defensa en profundidad: detección de PII en la ingesta y en la salida. El límite de alcance se define en las instrucciones y se verifica con evaluaciones. Ampliar permisos o quitar filtros empeora la seguridad.",CASO1),
q(C1,"Caso 1. Debe cumplir el requisito de personalización. ¿Qué diseño propone?",
  "Usar la conversación o el hilo para el contexto de la sesión actual y un almacén de memoria a largo plazo del agente, aislado por usuario, del que se extraen datos relevantes de las conversaciones y que se consulta al iniciar cada sesión",
  ["Una única memoria compartida por todos los usuarios","Guardar los datos de cada usuario en las instrucciones del sistema","Reiniciar la conversación en cada mensaje para no acumular contexto"],
  "El contexto de la sesión vive en la conversación; recordar entre sesiones exige memoria persistente por usuario. Compartir la memoria entre usuarios filtraría datos personales, y las instrucciones del sistema son comunes a todos. (La memoria de agentes de Foundry puede estar en vista previa; el diseño por usuario aplica igualmente.)",CASO1),
]
CASO2="""CASO 2: Helios Energía (finanzas)

Entorno
- Proyecto de Microsoft Foundry y servicio de Azure AI Search.
- Finanzas recibe unas 50 000 facturas al mes de proveedores, en PDF y escaneos, con tablas, logotipos y diseños variados.
- Los contratos de los proveedores (PDF) están en un repositorio con permisos por equipo y también en un índice de Azure AI Search.

Problemas
- La revisión manual de que cada factura cumple los precios y condiciones de su contrato es lenta.
- Los analistas hacen preguntas largas sobre los contratos que combinan varias cláusulas y dependen de respuestas anteriores del chat. La búsqueda actual no las resuelve bien.

Requisitos
- Extraer proveedor, número, total y líneas de cada factura, y compararlos con los precios del contrato correspondiente y con una tabla de precios de referencia.
- Las facturas con baja confianza de extracción o con discrepancias deben revisarse por una persona.
- Cada decisión automática debe quedar auditada.
- Cada analista solo puede ver los contratos de su equipo.
- Solo se usa autenticación de Microsoft Entra, sin claves."""
QS+=[
q(C2,"Caso 2. Debe elegir cómo analizar cada factura frente a su contrato y a la tabla de precios de referencia. ¿Qué configuración de Azure Content Understanding usa?",
  "Un analizador en modo avanzado (pro) con varios archivos de entrada (factura y contrato) y la tabla de precios como datos de referencia",
  ["Un analizador estándar de tarea única que lea solo la factura","Un modelo de lenguaje que lea los PDF sin analizador","OCR con expresiones regulares para extraer los importes"],
  "El modo avanzado añade razonamiento de varios pasos, admite varios archivos de entrada y permite asociar datos de referencia para vincular, validar y enriquecer, que es justo comparar factura, contrato y tabla de precios. El modo estándar procesa un archivo cada vez, y las otras opciones no manejan diseños variados ni validación.",CASO2),
o(C2,"Caso 2. Ordene el flujo de procesamiento de una factura que cumple los requisitos de revisión humana y auditoría.",
  ["La factura llega al almacenamiento y se envía al analizador","Se extraen los campos con sus puntuaciones de confianza","Se comparan los datos con el contrato y la tabla de precios y se generan las discrepancias","Si la confianza es baja o hay discrepancias, la factura va a revisión humana; en caso contrario se aprueba automáticamente","Se registra la decisión, los datos de origen y quién la aprobó en el registro de auditoría"],
  "Primero se extrae con confianza, luego se valida contra el contrato y solo después se decide si interviene una persona. La auditoría cierra el flujo y debe incluir tanto las aprobaciones automáticas como las manuales.",CASO2),
q(C2,"Caso 2. Los analistas necesitan responder preguntas largas sobre contratos, que combinan varias cláusulas y dependen del historial del chat. ¿Qué solución de recuperación recomienda?",
  "Recuperación agéntica en Azure AI Search: una base de conocimiento que descompone la consulta en subconsultas paralelas con el historial de la conversación, las reordena semánticamente y combina los resultados",
  ["Búsqueda por palabras clave con un perfil de puntuación","Una única consulta vectorial con un umbral alto","Aumentar el valor top-k de una consulta de palabras clave"],
  "La recuperación agéntica está diseñada para preguntas con varias peticiones o que dependen del contexto previo. Añade latencia, pero ese compromiso es aceptable en un copiloto de análisis. Las demás opciones recuperan con una sola consulta y no usan el historial.",CASO2),
q(C2,"Caso 2. Cada analista solo debe ver los contratos de su equipo en las respuestas del asistente. ¿Cómo lo implementa?",
  "Aplicar en Azure AI Search un filtro de seguridad con la identidad y los grupos del analista (o el control de acceso a nivel de documento) en cada consulta, antes de que el contenido llegue al modelo",
  ["Pedir en el prompt del sistema que no muestre contratos de otros equipos","Ocultar los contratos ajenos en la interfaz de usuario después de recibir la respuesta","Crear un agente por analista con una clave de API distinta"],
  "El control de acceso debe aplicarse en el origen de los datos, antes de que el modelo vea el contenido: un prompt no es un control de seguridad y ocultar en la interfaz no impide que el modelo use los datos. Las claves individuales tampoco cumplen la restricción de usar solo Entra.",CASO2),
q(C2,"Caso 2. Debe cumplir el requisito de autenticación sin claves en toda la solución (aplicación, búsqueda y almacenamiento). ¿Qué configuración es la correcta?",
  "Usar identidades administradas con roles de datos de mínimo privilegio para cada servicio (por ejemplo, Search Index Data Reader para la aplicación y Storage Blob Data Reader para el indexador) y deshabilitar la autenticación por claves en los recursos",
  ["Guardar las claves de cada servicio en Key Vault y leerlas desde la aplicación","Usar la clave de administrador de la búsqueda para todas las operaciones","Dar el rol Owner a la identidad de la aplicación en la suscripción"],
  "Autenticación sin claves significa que ni el código ni la configuración manejan secretos: las identidades se autentican con Entra y cada una recibe solo el rol de datos que necesita. Guardar claves en Key Vault sigue siendo autenticación por claves, y Owner infringe el mínimo privilegio.",CASO2),
]
if __name__=='__main__':
    build('AI103C','data-ai103-cases.js','AI-103: preguntas de casos originales (con estudios de caso) según la guía oficial de habilidades. Generado por scripts/bank_src/ai103_cases.py',QS)
