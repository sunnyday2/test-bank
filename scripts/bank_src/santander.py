import sys,os,textwrap
sys.path.insert(0,os.path.dirname(__file__))
from common import q,build
# Prueba de comprensión verbal de Santander Open Academy (plataforma Clevry), capturas de Drive/kiro-acceso/SantanderUniversity.
# Formato: se lee un texto y se decide si cada afirmación es Verdadera, Falsa o No sabría decir, usando solo la información del texto.
# Las capturas no muestran las respuestas: se dedujeron aplicando las reglas de este tipo de prueba, y cada explicación cita la frase
# del texto en la que se basa. Se omitieron 2 afirmaciones del texto «Diversidad de la vida silvestre» (las 7 y 8) porque admiten
# más de una respuesta razonable. Los textos «Alimentos naturales», «Hola oscuridad mi vieja amiga» y «New World Power» aparecen
# sin afirmaciones en las capturas, así que no se usaron.
OPTS=["Verdadero","Falso","No sabría decir"]
RULE=" Regla: Verdadero si se deduce del texto, Falso si el texto lo contradice, No sabría decir si el texto no da información suficiente."
def W(t): return '\n\n'.join(textwrap.fill(p,95) for p in t.strip().split('\n'))
ANT=W("""La vasta extensión de la Antártida se está convirtiendo en la última opción para los turistas que anhelan experimentar su inusual belleza y su singular vida salvaje.
La Antártida es, sin embargo, más que un área virgen de excepcional belleza natural, también tiene un efecto importante en el clima mundial, su enorme extensión impacta en el movimiento de las mareas y los vientos. Actúa como un entorno invaluable para que los científicos estudien el planeta, con condiciones casi similares a las de un laboratorio y una excelente visibilidad que no se ve afectada por los problemas del vapor de agua. Su temperatura apenas supera los -20 °C, incluso durante su verano, y en invierno el sol no sale nunca.
Esta singularidad también lo hace delicado y, por lo tanto, el desarrollo del turismo debe causar una gran preocupación. La perspectiva de visitantes que requieran la construcción de restaurantes, hoteles, aeropuertos, etc. ha preocupado a los ambientalistas que sienten que los ecosistemas de la fauna vulnerable pueden verse afectados irreversiblemente.
Sin embargo, por el lado positivo, el turismo es una perspectiva mucho más preferible y probablemente menos destructiva que la minería (que recientemente ha sido prohibida durante al menos 50 años) o incluso la extracción de petróleo. La forma en que se desarrolla el turismo se puede controlar para que tenga el menor efecto posible. Permitir que las personas experimenten la realidad de la Antártida podría inspirarles a interesarse en preservarla y protegerla mucho más que simplemente leer sobre ella en revistas o verla en televisión.""")
EUR=W("""Tras un acuerdo establecido hace 4 años entre 53 naciones europeas, se han logrado algunos avances en la designación de áreas como parques naturales protegidos. El 17% de la superficie terrestre europea está ahora protegida, en comparación con una media mundial de menos del 13%.
Esta protección de áreas designadas tiene como objetivo proteger la diversidad de la vida silvestre en Europa. Sin embargo, se necesitarán más compromisos para abordar la enorme pérdida de hábitats naturales en la década de 1990, cuando se eliminaron 7,000 kilómetros cuadrados de bosques y campos de Europa para crear parques comerciales, carreteras y edificios.
La protección de las aves y los mamíferos más raros de Europa requiere nuevos incentivos para los agricultores. Desafortunadamente, esto entrará en conflicto con las reglas de libre comercio de la Organización Mundial del Comercio.""")
MVI=W("""UTOPIA es una publicación de Mundo Verde Internacional, una de las primeras organizaciones 'Green Publishing' en reclamar estatus internacional. Mundo Verde Internacional publica revistas en cinco países: Reino Unido, Estados Unidos, Suiza, Alemania y Francia.
La revista UTOPIA se inició en el Reino Unido hace siete años. La versión americana se lanzó hace dos años. Al igual que la versión del Reino Unido, ha sido un gran éxito.
Mundo Verde Internacional se creó originalmente hace trece años para publicar libros que promueven el cuidado y la preocupación por nuestro medio ambiente en todo el mundo. La revista ONE PEOPLE fue lanzada por Mundo Verde Internacional hace nueve años en el Reino Unido.
Además de la publicación, Mundo Verde Internacional organiza exposiciones, conciertos y festivales que promueven la conciencia ambiental. Una parte de las ganancias de estos eventos se dona al grupo ambientalista Amigos del Planeta.
Mundo Verde Internacional tiene como objetivo fomentar la conciencia ambiental en todos los niveles. Han establecido una red internacional donde la información se puede intercambiar y cotejar con rapidez y facilidad, lo que les permite que la gente sepa lo que está sucediendo en su planeta antes de que el daño sea irreparable. En el pasado, han estado usando solo la palabra escrita, pero están planeando diversificarse hacia otros medios, con una gama de videos y una estación de radio francesa en proceso.""")
MOD=W("""En los últimos años, la industria de la moda se ha defendido a sí misma como promotora de la ecología. Las revistas de moda han exhibido extensiones de moda "verdes", los fabricantes de camisetas imprimen logotipos de "salvemos nuestro planeta" y los mejores diseñadores producen colecciones que giran en torno a un mensaje medioambiental.
A pesar de esto, la industria de la confección daña continuamente a nuestro planeta y a la raza humana. Los pesticidas y fertilizantes de los campos de algodón en Sudán alguna vez contaminaron el agua potable, lo que provocó que el 70% de la población contrajera una enfermedad diarreica a la que los niños son particularmente susceptibles.
Algunas empresas han avanzado; la tienda FUTURE tiene una gama de productos elaborados con algodón orgánico sin blanquear y las boutiques NICE ONE han reducido el uso de productos químicos en la producción de tejidos. Sin embargo, no es fácil para el consumidor de moda verde. Estas innovaciones son, en realidad, pocas y distantes entre sí.
Muchos creen que comprar fibras naturales es un paso positivo, aunque el algodón es, de hecho, un cultivo vulnerable que requiere grandes cantidades de agua y productos químicos tóxicos para los rendimientos que esperan los agricultores modernos. Esto ha dado a las fibras sintéticas muchos seguidores, pero hay que recordar que no son biodegradables (no se pudren en el suelo).""")
TXT={"Antártida - ¿Podría ser tu próxima elección de vacaciones?":ANT,
     "Diversidad de la vida silvestre - progreso europeo en la protección de la naturaleza":EUR,
     "Mundo Verde Internacional":MVI,
     "Moda respetuosa con el medio ambiente - ¿Es posible?":MOD}
ALI=W("""Estudios recientes han reconfirmado los vínculos entre una alimentación saludable y la salud psicológica. Por el contrario, se ha demostrado que los déficits nutricionales están relacionados con comportamientos violentos y antisociales.
En un estudio, los hombres en las cárceles británicas recibieron suplementos nutricionales que contenían las necesidades diarias recomendadas de vitaminas y minerales, mientras que un grupo paralelo de prisioneros recibió placebos (es decir, suplementos falsos). Los presos que recibieron los suplementos reales durante cuatro meses cometieron un promedio de 26 por ciento menos violaciones en comparación con el período de cuatro meses anterior.
En un estudio diferente, la comida chatarra que consumían 3.000 adolescentes encarcelados fue reemplazada por opciones más saludables que contenían alimentos menos refinados y menos azúcar. Durante el año en que se modificaron las dietas, los incidentes violentos y antisociales disminuyeron casi a la mitad.
Estos resultados son típicos de los hallazgos de muchos estudios durante los últimos 25 años, que han demostrado que una dieta con menos azúcar y alimentos más naturales que contienen vitaminas y minerales, resulta en comportamientos menos violentos y antisociales tanto para niños como para adultos.""")
OSC=W("""La contaminación lumínica es causada por la luz artificial del alumbrado público, las lámparas de seguridad, los reflectores y la iluminación de los edificios. El resplandor naranja en el cielo nocturno que ves sobre las áreas urbanas es causado por la contaminación lumínica.
La contaminación lumínica ha reducido nuestra capacidad de ver el cielo nocturno y tiene un impacto adverso en la vida silvestre. Las luminarias mal diseñadas o instaladas, que permiten que una proporción significativa de la luz brille hacia arriba, contribuyen a la contaminación lumínica.
Como ocurre con otras formas de contaminación, tiene una serie de efectos nocivos en nuestro medio ambiente. La investigación ha indicado que la contaminación lumínica es responsable de la muerte de aves migratorias causada por colisiones con edificios iluminados, así como de la alteración del comportamiento de las aves causada por el falso amanecer de las luces de la calle. Además, se interrumpen las funciones urbanas de árboles, arbustos y plantas controladas por la duración del día (por ejemplo, caída de hojas y floración).
Los astrónomos fueron de los primeros en notar los efectos de la contaminación lumínica; Hace 10 años, Urano era claramente visible, pero hoy solo la luna y las estrellas más brillantes son visibles a simple vista.
El alcance de la contaminación lumínica se puede reducir drásticamente mediante una serie de medidas simples, como colocar la iluminación correctamente y dirigirla hacia abajo, utilizando solo la cantidad necesaria de iluminación y apagando la iluminación innecesaria.""")
NWP=W("""New World Power (NWP) es la nueva empresa de energía formada recientemente por la fusión de Lexco Oil, Starr Petroleum y Elixir. NWP está emprendiendo una campaña publicitaria de varios millones de libras para comunicar sus valores de cuidado y credenciales verdes recién descubiertos. Pero ¿pueden los gigantes petroquímicos, que han sido acusados por grupos ambientalistas de diversos crímenes contra el planeta, realmente pasar a una página nueva y más verde?
NWP no es la única en presentar una cara más verde y más cuidadosa al mercado. El concepto de «responsabilidad social corporativa», en el que las empresas deciden voluntariamente contribuir a una sociedad mejor y a un medio ambiente más limpio, está ganando lugar en la agenda.
Los cínicos podrían cuestionar los motivos detrás de estas decisiones ecológicas. ¿Está NWP simplemente tomando distancia entre sí misma y sus principales rivales, que también han sido criticados por los ambientalistas por acciones pasadas? Sin embargo, NWP ha comprometido 30 millones de libras a proyectos comunitarios, principalmente en África, donde ha ocurrido el peor daño ambiental por la búsqueda de petróleo.
Los aumentos en los niveles de «gasto ético» sugieren que los consumidores en el Reino Unido otorgan un mayor valor a los temas relacionados con las prácticas comerciales sostenibles y los problemas ambientales. ¿Podría ser que empresas como NWP buscan alinearse con esta tendencia para promover sus intereses comerciales?""")
TXT.update({"Alimentos naturales - alimentación saludable para una sociedad armoniosa":ALI,"Hola oscuridad mi vieja amiga":OSC,"New World Power - ¿Qué hay de nuevo?":NWP})
def vf(title,stmt,ans,why):
    d=q(title,"Lea el texto. Según la información del texto, la afirmación es: «%s»"%stmt,ans,[x for x in OPTS if x!=ans],why+RULE,code=TXT[title])
    d['fixed']=OPTS; return d
A,E,M,F=list(TXT)[:4]
QS=[
vf(A,"La construcción de edificios para turistas destruiría el equilibrio ecológico natural de la Antártida.","No sabría decir",
  "El texto solo dice que a los ambientalistas les preocupa y «sienten» que los ecosistemas «pueden verse afectados». Es una opinión y una posibilidad, no un hecho que el texto afirme o niegue."),
vf(A,"Durante tres meses en verano el sol de la Antártida nunca se pone.","No sabría decir",
  "El texto solo dice que en invierno el sol no sale nunca. No habla de lo que ocurre con el sol en verano ni de ningún periodo de tres meses."),
vf(A,"El turismo puede tener implicaciones positivas para la preservación de la Antártida.","Verdadero",
  "El último párrafo dice que, «por el lado positivo», ver la Antártida en persona podría inspirar a la gente a preservarla y protegerla."),
vf(A,"Es probable que el turismo sea más dañino para el medio ambiente de la Antártida que la minería o la perforación.","Falso",
  "El texto dice lo contrario: el turismo es «probablemente menos destructivo» que la minería o la extracción de petróleo."),
vf(E,"En Europa, más superficie terrestre está protegida de lo que es típico en otras partes del mundo.","Verdadero",
  "Europa tiene protegido el 17% de su superficie, frente a una media mundial de menos del 13%."),
vf(E,"No se designaron nuevas áreas de protección durante el decenio de 1990.","No sabría decir",
  "Sobre los años 90 el texto solo dice que se perdieron 7.000 km² de hábitats. No dice si en esa década se crearon o no áreas protegidas."),
vf(M,"Mundo Verde Internacional coordina una variedad de eventos que comparten un tema ambiental.","Verdadero",
  "El texto dice que organiza exposiciones, conciertos y festivales que promueven la conciencia ambiental."),
vf(M,"Mundo Verde Internacional ha utilizado el video y la radio como métodos de comunicación.","Falso",
  "El texto dice que hasta ahora solo han usado la palabra escrita y que el video y la radio están «en proceso», es decir, todavía no se usan."),
vf(M,"ONE PEOPLE fue la primera revista publicada por Mundo Verde Internacional.","No sabría decir",
  "ONE PEOPLE (hace 9 años) es anterior a UTOPIA (hace 7). Pero la organización publica revistas en cinco países y el texto no dice cuándo empezaron las de Suiza, Alemania y Francia, así que no se puede saber si fue la primera."),
vf(M,"UTOPIA se publica en cuatro idiomas diferentes.","No sabría decir",
  "Solo se mencionan las ediciones de UTOPIA del Reino Unido y de Estados Unidos. Las revistas de los cinco países no tienen por qué ser UTOPIA, y el texto no habla de idiomas."),
vf(F,"En los últimos años, la industria de la moda ha tratado de distanciarse de las preocupaciones medioambientales.","Falso",
  "El texto dice lo contrario: la industria de la moda se ha presentado como «promotora de la ecología»."),
vf(F,"Los consumidores tienen muchas opciones ecológicas para elegir.","Falso",
  "El texto dice que no es fácil para el consumidor de moda verde y que las innovaciones son «pocas y distantes entre sí»."),
vf(F,"Las fibras sintéticas son tan dañinas para el medio ambiente como las naturales.","No sabría decir",
  "El texto menciona un problema de cada una (el algodón necesita agua y químicos, y las sintéticas no son biodegradables), pero no compara cuánto daño hacen."),
vf(F,"En los últimos años, la mayoría de las revistas de moda han llevado el mensaje «verde».","No sabría decir",
  "El texto dice que «las revistas de moda han exhibido» moda verde, pero no dice cuántas. «La mayoría» es una cantidad que el texto no da."),
]

# ---------- Afirmaciones creadas para este banco (los textos están en las capturas, las afirmaciones no) ----------
# New World Power se tradujo al español desde el original en inglés de la captura.
CR=" (Afirmación creada para este banco: no aparece en las capturas.)"
AL,OS,NW=list(TXT)[4:]
QS+=[
vf(AL,"Los déficits nutricionales se han relacionado con comportamientos violentos y antisociales.","Verdadero","El primer párrafo lo dice de forma directa."+CR),
vf(AL,"En el estudio con presos británicos, todos los participantes recibieron suplementos nutricionales reales.","Falso","Un grupo paralelo de prisioneros recibió placebos, es decir, suplementos falsos."+CR),
vf(AL,"Los adolescentes del segundo estudio eran de origen británico.","No sabría decir","El texto solo dice que eran 3.000 adolescentes encarcelados. No menciona su país ni su origen."+CR),
vf(AL,"Según el texto, una dieta con menos azúcar reduce los comportamientos violentos solo en los adultos.","Falso","La última frase dice que los resultados valen «tanto para niños como para adultos»."+CR),
vf(OS,"La contaminación lumínica afecta a las plantas además de a los animales.","Verdadero","El texto dice que se interrumpen las funciones de árboles, arbustos y plantas, como la caída de hojas y la floración."+CR),
vf(OS,"Urano se ve hoy a simple vista tan claramente como hace 10 años.","Falso","El texto dice que hace 10 años Urano era claramente visible, pero hoy solo se ven la luna y las estrellas más brillantes."+CR),
vf(OS,"Varias ciudades ya aplicaron medidas para reducir la contaminación lumínica.","No sabría decir","El texto describe medidas posibles, pero no dice si alguna ciudad las aplicó."+CR),
vf(OS,"Apagar la iluminación innecesaria no tiene ningún efecto sobre la contaminación lumínica.","Falso","El último párrafo incluye apagar la iluminación innecesaria entre las medidas simples que reducen drásticamente la contaminación lumínica."+CR),
vf(NW,"New World Power se formó por la fusión de tres empresas.","Verdadero","El texto dice que surgió de la fusión de Lexco Oil, Starr Petroleum y Elixir."+CR),
vf(NW,"Los proyectos comunitarios de NWP se concentran principalmente en Europa.","Falso","El texto dice que se concentran principalmente en África."+CR),
vf(NW,"La campaña publicitaria de NWP costará más de 30 millones de libras.","No sabría decir","Del costo de la campaña el texto solo dice que será de «varios millones de libras». Los 30 millones son el compromiso con proyectos comunitarios, que es otra cosa."+CR),
vf(NW,"El texto afirma que el único motivo de NWP para sus decisiones ecológicas es mejorar su imagen.","Falso","El texto solo plantea preguntas («¿Podría ser que…?») y menciona un compromiso real de 30 millones de libras. No afirma ningún motivo único."+CR),
]
build('SANTANDER','data-santander.js','Santander Open Academy (Clevry): comprensión verbal Verdadero / Falso / No sabría decir. Capturas de Drive/kiro-acceso/SantanderUniversity. Generado por scripts/bank_src/santander.py',QS)
