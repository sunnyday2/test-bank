# Preguntas creadas a partir de las 5 diapositivas de Drive/kiro-acceso/AWS (clase del AWS Student Builder Group, 22-dic-2026):
# 11 "Cuatro formas de pagar EC2", 17 "¿Dónde guardas tus datos en AWS?", 18 "Almacenamiento: qué te cobran",
# 20 "Herramientas de costos: antes, durante y después", 25 "Si ves los nombres antiguos" (planes de soporte).
# Datos verificados con la documentación de AWS (precios de EC2, S3, EBS, EFS, AWS Billing and Cost Management y AWS Support).
import zlib,random
F="Facturación, precios y costos"; S="Almacenamiento"; P="Soporte y planes de AWS"
def q(t,text,good,bad,n):
    good=good if isinstance(good,list) else [good]
    opts=good+bad; idx=list(range(len(opts))); random.Random(zlib.crc32(text.encode())).shuffle(idx)
    return dict(q=text,o=[opts[i] for i in idx],c=sorted(idx.index(i) for i in range(len(good))),t=t,n=n)
def o(t,text,steps,n):
    return dict(q=text,ord=True,o=steps,c=[],t=t,n=n)
SLIDES=[
# --- diapositiva 11: formas de pagar EC2 ---
q(F,"Una carga de trabajo nueva tiene un uso impredecible y no se quiere ningún compromiso. ¿Qué opción de compra de EC2 elige?",
  "On-Demand",["Savings Plans de 3 años","Reserved Instances de 1 año","Dedicated Host reservado"],
  "On-Demand no tiene compromiso y se paga por segundo (Linux, mínimo 60 s) o por hora. Es la opción adecuada mientras no se conoce el patrón de uso. Savings Plans y Reserved exigen 1 o 3 años."),
q(F,"Una empresa tiene un uso estable de EC2 durante los próximos 3 años y quiere el mayor descuento sin perder la garantía de que las instancias no se interrumpan. ¿Qué elige?",
  "Savings Plans o Reserved Instances con compromiso de 1 o 3 años",["Spot Instances","On-Demand","Dedicated Hosts On-Demand"],
  "Con un compromiso de 1 o 3 años, Savings Plans y Reserved Instances descuentan hasta un 72 % frente a On-Demand. Spot descuenta más (hasta 90 %), pero AWS puede recuperar la capacidad, así que no sirve si las instancias no se pueden interrumpir."),
q(F,"¿Qué afirmación sobre las instancias Spot es correcta?",
  "Pueden costar hasta un 90 % menos que On-Demand, pero AWS puede recuperarlas con un aviso de dos minutos",
  ["Garantizan capacidad durante 1 o 3 años","Se ejecutan en un servidor físico dedicado al cliente","Tienen un precio fijo que nunca cambia"],
  "Spot usa capacidad libre de EC2 con grandes descuentos. A cambio, AWS puede interrumpir la instancia con dos minutos de aviso, por lo que conviene para cargas tolerantes a fallos o flexibles."),
q(F,"Una licencia de software se cobra por socket físico y el área de cumplimiento exige un servidor físico exclusivo. ¿Qué opción de EC2 usa?",
  "Dedicated Host",["Spot Instances","On-Demand en hardware compartido","Savings Plans de cómputo"],
  "Un Dedicated Host es un servidor físico asignado a un solo cliente, con visibilidad de sockets y núcleos, lo que permite usar licencias propias (BYOL) y cumplir requisitos de aislamiento."),
o(F,"Ordene las opciones de compra de EC2 de menor a mayor descuento típico frente al precio On-Demand.",
  ["On-Demand (sin descuento)","Savings Plans o Reserved Instances (hasta 72 %)","Spot Instances (hasta 90 %)"],
  "On-Demand es la referencia de precio. Los compromisos de 1 o 3 años descuentan hasta un 72 % y Spot hasta un 90 %, a cambio de poder ser interrumpido."),
# --- diapositiva 17: dónde guardar los datos ---
q(S,"Varias instancias EC2 deben leer y editar los mismos documentos a la vez, como en una carpeta compartida. ¿Qué servicio usa?",
  "Amazon EFS",["Amazon EBS","Amazon S3 Glacier Deep Archive","Instance store"],
  "EFS es un sistema de archivos compartido (NFS) que pueden montar muchas instancias al mismo tiempo. Un volumen EBS normal se conecta a una instancia, y Glacier Deep Archive es para archivado."),
q(S,"Necesita el disco donde se instalan el sistema operativo y los programas de un servidor EC2. ¿Qué servicio usa?",
  "Amazon EBS",["Amazon S3","Amazon EFS","Amazon CloudFront"],
  "EBS proporciona volúmenes de bloque, como el disco de una laptop, para el sistema operativo y las aplicaciones de una instancia EC2."),
q(S,"Quiere guardar fotos, videos y copias de seguridad para abrirlos por internet, como en Google Drive. ¿Qué servicio usa?",
  "Amazon S3",["Amazon EBS","Amazon EFS","Instance store"],
  "S3 es almacenamiento de objetos accesible por HTTP(S), con durabilidad de 11 nueves y varias clases de almacenamiento."),
# --- diapositiva 18: qué te cobran ---
q(S,"Aprovisiona un volumen EBS de 500 GB y solo usa 50 GB. ¿Cuánto almacenamiento paga?",
  "500 GB, porque EBS cobra por la capacidad aprovisionada",["50 GB, porque EBS cobra por lo usado","Nada mientras la instancia esté detenida","Solo las solicitudes de lectura"],
  "EBS se factura por GB aprovisionado al mes (más IOPS o rendimiento si se aprovisionan), aunque el disco esté vacío o la instancia detenida."),
q(S,"¿Cómo se cobra el almacenamiento de Amazon EFS?",
  "Por los GB realmente usados: crece y se reduce con los archivos",["Por la capacidad aprovisionada por adelantado","Por número de instancias conectadas, sin importar los datos","Es gratis si se usa con EC2"],
  "EFS es elástico: se paga por el almacenamiento usado, que aumenta y disminuye al añadir o eliminar archivos."),
q(S,"Además de los GB guardados, ¿qué otros conceptos se cobran en Amazon S3? (Seleccione dos.)",
  ["Las solicitudes (por ejemplo, PUT y GET) y la recuperación de datos de algunas clases","La transferencia de datos de salida a internet"],
  ["El número de buckets creados","La cantidad de usuarios de IAM con acceso"],
  "S3 cobra almacenamiento, solicitudes, recuperación en las clases de acceso poco frecuente y Glacier, y la transferencia de datos de salida. Crear buckets o usuarios IAM no tiene costo."),
o(S,"Ordene estas clases de S3 desde la de acceso más frecuente (almacenamiento más caro) hasta la de acceso más raro (almacenamiento más barato).",
  ["S3 Standard","S3 Standard-IA","S3 Glacier Instant Retrieval","S3 Glacier Flexible Retrieval","S3 Glacier Deep Archive"],
  "A medida que se baja en la lista, guardar cuesta menos y recuperar cuesta más o tarda más: Standard para acceso frecuente, Standard-IA e Instant Retrieval para acceso poco frecuente con lectura en milisegundos, Flexible Retrieval en minutos u horas y Deep Archive en horas."),
q(S,"No sabe con qué frecuencia se accederá a unos datos en S3 y quiere que AWS los mueva automáticamente a la clase más barata. ¿Qué clase usa?",
  "S3 Intelligent-Tiering",["S3 Standard","S3 One Zone-IA","S3 Glacier Deep Archive"],
  "Intelligent-Tiering vigila el acceso de cada objeto y lo mueve entre niveles automáticamente, sin costos de recuperación, a cambio de una pequeña tarifa de supervisión por objeto."),
# --- diapositiva 20: herramientas de costos ---
o(F,"Ordene las herramientas de costos según el momento en que se usan: antes de desplegar, durante el uso y después para analizar.",
  ["AWS Pricing Calculator: estimar el costo","AWS Budgets: alertar si se supera el presupuesto","AWS Cost Explorer: analizar el gasto"],
  "Pricing Calculator estima antes de crear recursos, Budgets (junto con Cost Anomaly Detection) vigila durante el uso, y Cost Explorer (junto con el Cost and Usage Report) analiza después."),
q(F,"Quiere que AWS detecte automáticamente gastos inusuales con aprendizaje automático y le avise. ¿Qué herramienta usa?",
  "AWS Cost Anomaly Detection",["AWS Pricing Calculator","AWS Artifact","AWS Organizations"],
  "Cost Anomaly Detection usa aprendizaje automático para detectar gastos anómalos y enviar alertas. Pricing Calculator solo estima antes de desplegar."),
q(F,"Necesita el detalle más completo de costos y uso, línea por línea, para cargarlo en una herramienta de análisis. ¿Qué usa?",
  "AWS Cost and Usage Report (CUR)",["AWS Budgets","AWS Pricing Calculator","AWS Trusted Advisor"],
  "El Cost and Usage Report entrega los datos de facturación más detallados en S3, listos para analizar con Athena, QuickSight u otras herramientas."),
# --- diapositiva 25: nombres antiguos de los planes de soporte ---
q(P,"Según los cambios de AWS Support, ¿a qué plan pasan los clientes de los planes Developer y Business?",
  "Business Support+",["Enterprise","Unified Operations","Basic"],
  "AWS reorganizó el soporte en Business Support+, Enterprise y Unified Operations. Developer y Business se retiran el 1 de enero de 2027 y sus clientes pueden pasar a Business Support+."),
q(P,"¿Qué ocurre con el plan Enterprise On-Ramp?",
  "Se retira el 1 de enero de 2027 y sus clientes pasan a Enterprise Support",["Se convierte en Business Support+","Se mantiene sin cambios","Pasa a llamarse Basic"],
  "Durante 2026 los clientes de Enterprise On-Ramp se actualizan automáticamente a Enterprise Support, que incluye un TAM designado. Antes, On-Ramp ofrecía un grupo (pool) de TAM."),
q(P,"En los bancos de preguntas antiguos, ¿qué plan ofrecía soporte técnico solo por correo en horario laboral?",
  "Developer",["Business","Enterprise On-Ramp","Enterprise"],
  "Developer daba acceso por correo en horario laboral. Business añadía soporte 24/7 por teléfono y chat, y Enterprise On-Ramp un grupo de TAM. Los tres se retiran el 1 de enero de 2027."),
o(P,"Ordene los planes de soporte antiguos de AWS de menor a mayor nivel de servicio.",
  ["Basic","Developer","Business","Enterprise On-Ramp","Enterprise"],
  "Es la escala que aparece en los exámenes antiguos. Los planes actuales son Business Support+, Enterprise y Unified Operations."),
]
for s in SLIDES: s['n']+=" (Pregunta creada a partir de una diapositiva del AWS Student Builder Group).";
