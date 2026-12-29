import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from common import q,build
# Drive/kiro-acceso/Respuestas Microsoft Learn/DP-600: 7 capturas (evaluaciones de módulos de Microsoft Learn con la respuesta marcada como
# correcta: introducción a Fabric, lakehouse, almacén, centro de eventos y evaluación del módulo «elegir un almacén de datos», más el «Check your
# knowledge» del laboratorio de DAX) y la subcarpeta «Lab DP-600» con las instrucciones del laboratorio «Create DAX calculations in semantic models»
# (DP-600Lab.txt y sus imágenes, que son pasos de laboratorio, no preguntas).
# De las capturas salen 18 preguntas (se omiten las respuestas elegidas incorrectamente: la primera captura tenía la pregunta 2 con CSV marcada
# como «Incorrect», y la segunda ya muestra Delta-Parquet como correcta). Las 14 del laboratorio están escritas para este banco a partir de
# los pasos del laboratorio y se marcan así en la explicación.
FAB="Fabric: fundamentos y elección del almacén de datos"
DAX="DAX: tablas calculadas, columnas y medidas (laboratorio)"
MOD="Modelos semánticos: conceptos (Check your knowledge)"
LAB=" (Pregunta creada para este banco a partir del laboratorio «Create DAX calculations in semantic models».)"
SI="Sí, es la opción ideal para este escenario"
NO="No, hay que elegir otro almacén de datos"
QS=[
q(FAB,"¿Cuál es un beneficio clave de usar Microsoft Fabric en proyectos de datos?","Proporciona un entorno único e integrado para colaborar en proyectos de datos",
  ["Permite que los profesionales de datos trabajen de forma independiente, sin colaboración","Requiere duplicar los datos entre sistemas para garantizar la disponibilidad"],
  "Fabric reúne en una sola plataforma SaaS la ingeniería, el almacenamiento, la ciencia de datos, el análisis en tiempo real y Power BI, sobre los mismos datos en OneLake, sin duplicarlos."),
q(FAB,"¿Cuál es el formato de almacenamiento predeterminado de OneLake?","Delta-Parquet",["JSON","CSV"],
  "OneLake guarda las tablas en formato Delta sobre archivos Parquet (columnar, comprimido y con transacciones). JSON y CSV pueden estar en la sección de archivos, pero no son el formato por defecto."),
q(FAB,"¿Qué experiencia de Fabric se usa para mover y transformar datos?","Data Factory",["Data Science","Data Warehousing"],
  "Data Factory ofrece canalizaciones y Dataflows Gen2 para ingerir, mover y transformar datos. Data Science sirve para modelos de aprendizaje automático y Data Warehousing para el almacén T-SQL."),
q(FAB,"¿Por qué es importante el modelo de almacenamiento unificado de OneLake para las capacidades de IA en Fabric?",
  "Porque herramientas de IA como Copilot y los agentes de datos pueden acceder a los mismos datos gobernados sin canalizaciones de preparación separadas",
  ["Porque exige convertir todos los datos a un formato propietario para procesarlos con IA","Porque almacena los modelos de IA junto con los datos que procesan"],
  "Al estar todos los datos en un único lago gobernado y en formato abierto, las herramientas de IA los usan directamente, sin copiarlos ni prepararlos aparte."),
q(FAB,"Un equipo de ciencia de datos debe procesar 50 TB de archivos CSV estructurados y registros web JSON semiestructurados mediante notebooks de Python, para análisis exploratorio y entrenar modelos de aprendizaje automático. ¿Es lakehouse la opción correcta?",SI,[NO],
  "Sí: lakehouse admite formatos mixtos (CSV, JSON), notebooks de Python/Spark, esquema en evolución y escala de petabytes. Es la opción típica para ciencia de datos."),
q(FAB,"Un equipo financiero debe crear un esquema de estrella en el que las tablas de dimensiones requieren operaciones UPDATE diarias mediante T-SQL para mantener dimensiones de cambio lento. ¿Es lakehouse la opción correcta?",NO,[SI],
  "No: el punto de conexión SQL de un lakehouse es de solo lectura. El almacén (warehouse) admite DML completo de T-SQL, incluidos UPDATE, DELETE y MERGE, para mantener modelos dimensionales."),
q(FAB,"Un equipo de BI con más de 10 años de experiencia en SQL Server debe crear modelos dimensionales con actualizaciones diarias de las dimensiones y combinaciones complejas de varias tablas para informes de Power BI. ¿Es el almacén (warehouse) la opción correcta?",SI,[NO],
  "Sí: la experiencia en SQL Server se traduce directamente al almacén de T-SQL, los modelos dimensionales se optimizan allí, las actualizaciones transaccionales sirven para mantener dimensiones y Power BI Direct Lake da un buen rendimiento."),
q(FAB,"Un equipo de análisis trabaja solo con T-SQL y necesita consultar datos de varios orígenes (dos almacenes diferentes y tablas Delta de un lakehouse) sin copiar ni mover datos. ¿Es el almacén la opción adecuada para sus consultas?",SI,[NO],
  "Sí: las consultas entre bases de datos de Fabric admiten la nomenclatura de tres partes (base.esquema.tabla) para unir datos de varios almacenes y de los puntos de conexión de análisis SQL de lakehouse sin copiar los datos."),
q(FAB,"Un equipo de informes analiza datos de ventas que se actualizan una vez al día, por lotes. Crean modelos dimensionales de esquema de estrella y escriben consultas T-SQL complejas con combinaciones de varias tablas. ¿Es el centro de eventos (eventhouse) la opción correcta?",NO,[SI],
  "No: el almacén (warehouse) es la opción adecuada para modelos dimensionales actualizados por lotes con análisis T-SQL e informes de BI."),
q(FAB,"Un equipo recopila datos de registro de aplicaciones de forma continua, pero solo los analiza una vez por semana para identificar tendencias y errores. Están dispuestos a aprender KQL si ofrece beneficios. ¿Es el centro de eventos (eventhouse) la opción correcta?",SI,[NO],
  "Sí: aunque el análisis sea semanal, la ingesta continua y la naturaleza de serie temporal de los registros hacen del centro de eventos una buena opción. El análisis de series temporales y la coincidencia de patrones de KQL funcionan bien con registros."),
q(FAB,"¿Qué almacén de datos analíticos de Microsoft Fabric proporciona compatibilidad completa con transacciones ACID de varias tablas a través de T-SQL?","Almacén (warehouse)",["Lakehouse","Centro de eventos (eventhouse)"],
  "El warehouse ofrece transacciones de varias tablas y DML completo de T-SQL. El lakehouse expone T-SQL en solo lectura y el eventhouse usa KQL."),
q(FAB,"Un equipo de ciencia de datos debe explorar una combinación de datos de transacciones estructurados y registros web semiestructurados mediante notebooks de Python. ¿Qué almacén de datos es el más adecuado?","Lakehouse",["Almacén (warehouse)","Centro de eventos (eventhouse)"],
  "Lakehouse maneja datos estructurados y semiestructurados con Spark y notebooks de Python."),
q(FAB,"¿Cuál es el lenguaje de consulta principal que usa el centro de eventos para el análisis de series temporales?","KQL (Kusto Query Language)",["T-SQL","Spark SQL"],
  "El eventhouse (basado en Kusto/Azure Data Explorer) se consulta con KQL, optimizado para registros, telemetría y series temporales."),
q(FAB,"Una organización debe crear un esquema de estrella con tablas de dimensiones que requieren actualizaciones frecuentes. ¿Qué almacén de datos admite mejor este requisito?","Almacén (warehouse)",["Lakehouse","Centro de eventos (eventhouse)"],
  "Solo el warehouse admite UPDATE, DELETE y MERGE de T-SQL para mantener dimensiones con frecuencia."),
q(FAB,"¿Qué característica permite acceder a los datos de un almacén de Fabric desde otro almacén sin copiar ni mover los datos?","Consultas entre bases de datos y accesos directos (shortcuts)",["Canalizaciones de datos","Ingesta de streaming"],
  "Las consultas entre bases de datos (nomenclatura de tres partes) y los accesos directos de OneLake permiten leer datos de otro elemento en su sitio. Las canalizaciones y la ingesta copian o mueven datos."),
# ---------- Check your knowledge ----------
q(MOD,"¿Qué afirmación sobre las tablas calculadas es verdadera?","Las tablas calculadas aumentan el tamaño del modelo semántico",
  ["Las tablas calculadas se evalúan usando el contexto de fila","Las tablas calculadas se crean en Power Query","Las tablas calculadas no pueden incluir columnas calculadas"],
  "Una tabla calculada materializa y almacena sus valores (se recalcula en cada actualización), por lo que ocupa espacio en el modelo. Se crea con DAX, no con Power Query, y sí puede tener columnas calculadas."),
q(MOD,"¿Qué afirmación sobre las columnas calculadas es verdadera?","Las fórmulas de las columnas calculadas se evalúan usando el contexto de fila",
  ["Las columnas calculadas se crean en el Editor de Power Query","Las fórmulas de una columna calculada solo pueden hacer referencia a columnas de su propia tabla","Las columnas calculadas no pueden relacionarse con columnas no calculadas"],
  "Una columna calculada se evalúa fila por fila. Puede usar columnas de otras tablas (por ejemplo, con RELATED) y puede participar en relaciones como cualquier otra columna."),
q(MOD,"¿Qué afirmación sobre las medidas es correcta?","Las medidas pueden hacer referencia directamente a otras medidas",
  ["Las medidas almacenan valores en el modelo semántico","Las medidas deben agregarse al modelo semántico para lograr la sumarización","Las medidas pueden hacer referencia directamente a columnas"],
  "Las medidas se calculan al consultar (no almacenan valores) y pueden usar otras medidas, como [Variance] usa [Target]. Una medida no puede referirse a una columna sin agregarla (SUM, AVERAGE…)."),
# ---------- Laboratorio de DAX ----------
q(DAX,"En el laboratorio se crea la tabla Date con CALENDARAUTO(6). ¿Qué significa el argumento 6?","Que el último mes del año es junio (el año fiscal termina en junio)",
  ["Que se generan 6 años de fechas","Que la tabla tiene 6 columnas","Que el calendario empieza el día 6 de cada mes"],
  "CALENDARAUTO(n) usa n como número del último mes del año; por omisión es 12 (diciembre). Con 6, los años completos van de julio a junio, como el año fiscal de Adventure Works."+LAB),
q(DAX,"La tabla Date creada con CALENDARAUTO(6) tiene 1826 filas. ¿Qué representa esa cantidad?","Cinco años completos de fechas (5 × 365 + 1 día por un año bisiesto)",
  ["Cinco años de 366 días","Seis años de 365 días","Un año por cada fila de la tabla Sales"],
  "CALENDARAUTO analiza las columnas de fecha del modelo y amplía el rango para tener años completos. 5 × 365 = 1825, más un 29 de febrero = 1826."+LAB),
q(DAX,"¿Qué hace la tabla calculada Salesperson = 'Salesperson (Performance)'?","Crea una copia de los datos de la tabla, sin copiar propiedades del modelo como la visibilidad o el formato",
  ["Crea una relación activa con la tabla original","Carga datos de un origen externo","Es un alias que no ocupa espacio en el modelo"],
  "Una tabla calculada materializa el resultado de la expresión DAX: copia datos, no propiedades. Por eso, en el laboratorio se vuelven a crear las relaciones y se ocultan columnas. Tampoco puede cargar datos externos: solo transformar lo que ya está en el modelo."+LAB),
q(DAX,"¿Qué valor devuelve la columna calculada Year = \"FY\" & YEAR('Date'[Date]) + IF(MONTH('Date'[Date]) > 6, 1) para el 15 de septiembre de 2019?","FY2020",["FY2019","FY2018","FY2021"],
  "El año fiscal termina en junio: los meses posteriores a junio pertenecen al año fiscal siguiente. Septiembre > 6, así que se suma 1 al año: 2019 + 1 = 2020."+LAB),
q(DAX,"Con las columnas Year y Quarter del laboratorio, ¿qué valor tiene Quarter para el 10 de noviembre de 2018? (Quarter = Year & \" Q\" & trimestre, donde enero-marzo = 3, abril-junio = 4, julio-septiembre = 1 y octubre-diciembre = 2.)","FY2019 Q2",["FY2018 Q4","FY2019 Q4","FY2018 Q2"],
  "Noviembre de 2018 es posterior a junio, por lo que el año fiscal es FY2019. Octubre-diciembre es el trimestre 2 del año fiscal."+LAB),
q(DAX,"En la matriz del laboratorio, los meses se muestran en orden alfabético en lugar de cronológico. ¿Cómo se corrige?","Creando una columna numérica MonthKey = YEAR*100 + MONTH y configurando Month para ordenarse por esa columna (Sort by column)",
  ["Cambiando el formato de la columna Month a fecha corta","Ordenando la matriz por Year en el menú contextual","Eliminando la columna Month del modelo"],
  "Los textos se ordenan alfabéticamente. MonthKey da un número ordenable por año y mes (por ejemplo, 201707 para julio de 2017), y «Ordenar por columna» hace que Month use ese orden. Después se oculta MonthKey."+LAB),
q(DAX,"¿Qué valor calcula MonthKey = (YEAR('Date'[Date]) * 100) + MONTH('Date'[Date]) para marzo de 2018?","201803",["2018003","20183","201830"],
  "2018 × 100 = 201800, más 3 = 201803."+LAB),
q(DAX,"En el laboratorio se crea la jerarquía Fiscal en la tabla Date. ¿Qué niveles la forman, de arriba hacia abajo?","Year, Quarter y Month",["Month, Quarter y Year","Date, Month y Year","Year y Date"],
  "Se crea desde la columna Year y se agregan Quarter y Month como niveles inferiores. Permite hacer drill-down por año fiscal, trimestre y mes."+LAB),
q(DAX,"¿Por qué se marca la tabla Date como tabla de fechas (Mark as Date Table)?","Para que Power BI sepa que la tabla define fechas (tiempo) y pueda usarla en cálculos de inteligencia de tiempo",
  ["Para que la tabla se oculte automáticamente","Para eliminar las relaciones con Sales y Targets","Para cargar fechas desde un origen externo"],
  "Hay que elegir la columna de fecha única (Date). Este diseño de tabla de fechas es adecuado si el origen no tiene una; con un data warehouse, lo apropiado es cargar su dimensión de fechas en vez de redefinir la lógica en el modelo."+LAB),
q(DAX,"¿Qué hace la medida Avg Price = AVERAGE(Sales[Unit Price]) que no hace arrastrar la columna Unit Price al visual?","Su agregación queda definida en el modelo y no se puede cambiar en el visual",
  ["Calcula el promedio por fila","Se puede cambiar a Sum desde el menú del campo","Almacena el resultado en el modelo"],
  "Con la columna, el autor de informes puede elegir Suma, Promedio, etc. (y, por ejemplo, sumar precios sin sentido). Con la medida no se puede cambiar la agregación, por eso en el laboratorio se oculta Unit Price y se exponen solo las medidas de precio."+LAB),
q(DAX,"¿Qué diferencia hay entre las medidas Orders = DISTINCTCOUNT(Sales[SalesOrderNumber]) y Order Lines = COUNTROWS(Sales)?",
  "Orders cuenta cada pedido una sola vez (valores distintos); Order Lines cuenta todas las filas de la tabla, es decir, las líneas de pedido",
  ["Son equivalentes","Orders cuenta filas y Order Lines cuenta valores distintos","Ambas cuentan solo valores en blanco"],
  "Un pedido puede tener varias líneas (filas de Sales con el mismo SalesOrderNumber). DISTINCTCOUNT ignora los duplicados y COUNTROWS cuenta todas las filas."+LAB),
q(DAX,"En la medida Target = IF(HASONEVALUE('Salesperson (Performance)'[Salesperson]), SUM(Targets[TargetAmount])), ¿qué ocurre en la fila de total de la tabla de vendedores?","Devuelve BLANK, porque en el total hay más de un vendedor filtrado",
  ["Devuelve la suma de todas las metas","Devuelve un error","Devuelve 0"],
  "HASONEVALUE es verdadera solo si hay un único valor de Salesperson en el contexto de filtro. En el total hay varios, así que la medida devuelve BLANK (no tiene sentido sumar metas individuales ahí)."+LAB),
q(DAX,"¿Por qué la medida Variance Margin usa DIVIDE([Variance], [Target]) en lugar del operador /?","Porque DIVIDE controla la división entre cero y devuelve BLANK (o un valor alternativo) en vez de un error",
  ["Porque DIVIDE es más rápido que cualquier otra función","Porque / no funciona con medidas","Porque DIVIDE redondea el resultado a dos decimales"],
  "DIVIDE(numerador, denominador [, alternativo]) evita el error de división entre cero, algo habitual cuando Target es BLANK o 0."+LAB),
q(DAX,"En el modelo del laboratorio, ¿qué pasa con una tabla que solo contiene medidas visibles (como Targets después de ocultar TargetAmount)?","Aparece al principio de la lista de tablas del panel de datos",
  ["Se elimina del modelo","Se oculta automáticamente","Pasa a ser una tabla calculada"],
  "Power BI muestra al principio las tablas que contienen solo medidas visibles. Para eso se oculta la columna TargetAmount."+LAB),
]
if __name__=='__main__':
    build('DP600L','data-dp600-lab.js','DP-600: evaluaciones de Microsoft Learn y laboratorio de DAX. Capturas y archivos de Drive/kiro-acceso/Respuestas Microsoft Learn/DP-600. Generado por scripts/bank_src/dp600_lab.py',QS)
