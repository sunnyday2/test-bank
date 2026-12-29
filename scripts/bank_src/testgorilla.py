import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from common import q,build
# Preguntas extraídas de las capturas de Drive/kiro-acceso/Logic - TestGorilla (15 imágenes; la captura del test de personalidad
# Big 5 se omite porque no tiene respuesta correcta). Respuestas resueltas y verificadas paso a paso; traducidas al español
# salvo la de atención al detalle, que depende de las palabras en inglés.
NUM="Razonamiento numérico"; LOG="Razonamiento lógico"; PRO="Resolución de problemas"; VER="Razonamiento verbal"
DET="Atención al detalle"; LEC="Comprensión lectora"; CRI="Pensamiento crítico"
QS=[
q(NUM,"Elija el siguiente número de la serie: 3 | 8 | 15 | 24 | 35 | ?","48",["42","36","46"],
  "Las diferencias son 5, 7, 9 y 11: aumentan de 2 en 2. La siguiente diferencia es 13, así que 35 + 13 = 48. También se puede ver que cada término es n² − 1 (4−1, 9−1, 16−1, 25−1, 36−1, 49−1)."),
q(NUM,"¿Cuál es el siguiente número de la secuencia? 25 | 49 | 97 | ?","193",["124","171","139"],
  "Las diferencias son 24 (49 − 25) y 48 (97 − 49): se duplican. La siguiente es 96, y 97 + 96 = 193. Equivale a multiplicar por 2 y restar 1 en cada paso."),
q(NUM,"50 evaluadores completan 25 casos de prueba en 10 días. Todos son igual de productivos. Un proyecto tiene 25 evaluadores y 50 casos de prueba. ¿Cuánto tardarán?","40 días",["2,5 días","10 días","56,5 días"],
  "50 evaluadores × 10 días = 500 días-persona para 25 casos, es decir, 20 días-persona por caso. 50 casos necesitan 1.000 días-persona, y con 25 evaluadores eso son 1.000 / 25 = 40 días. Hay el doble de trabajo con la mitad de personas, así que el tiempo se multiplica por 4."),
q(LOG,"Afirmaciones: algunos estudiantes tienen trabajo. Todos los que tienen trabajo tienen dinero. Conclusiones: 1) Algunos estudiantes tienen dinero. 2) Todos los que tienen dinero también tienen trabajo. ¿Qué conclusión se deduce?","Solo se deduce la conclusión 1",["Se deducen ambas conclusiones","Solo se deduce la conclusión 2","No se deduce ninguna"],
  "Los estudiantes con trabajo tienen dinero, así que algunos estudiantes tienen dinero (1 es válida). La afirmación dice que tener trabajo implica tener dinero, pero no lo contrario: puede haber personas con dinero sin trabajo, así que 2 no se deduce."),
q(LOG,"En un diagrama, el operador ♥ convierte PSTD en DTSP, y ABCF pasa por ♥ y luego por ★ y da FCBAA. ¿Cuál es el resultado de RLZF → ♥ → ★ → ★?","FZLRRR",["FZLRR","RLZFFF","FZLR"],
  "♥ invierte las letras (PSTD → DTSP, ABCF → FCBA). ★ repite la última letra (FCBA → FCBAA). Entonces RLZF → ♥ → FZLR → ★ → FZLRR → ★ → FZLRRR."),
q(LOG,"Seis ingredientes (A a F) se mezclan en orden, de izquierda a derecha. A va en la posición 3 y C en la 5. Además: A y D se añaden en pasos consecutivos, B se añade antes que A, y F no va justo antes ni justo después de C. ¿Qué ingrediente se añade al final?","E",["B","D"],
  "Quedan B, D, E y F para las posiciones 1, 2, 4 y 6. F no puede ir junto a C, así que no va en 4 ni en 6. B va antes que A, así que va en 1 o 2. Entonces B y F ocupan 1 y 2, D queda en 4 (consecutivo con A) y E queda en 6, la última."),
q(LOG,"Cinco pasos (C, D, E, F e Y) se ordenan por prioridad. F ocupa la cuarta posición. Además: E y F siempre van antes que Y, C va antes que D, y C y D no son consecutivos. ¿Qué paso se realiza primero?","Paso C",["Paso Y","Paso E","Paso D"],
  "Y debe ir después de F (posición 4), así que Y es el 5. Quedan C, D y E para 1, 2 y 3. C debe ir antes que D sin ser consecutivos, así que C es el 1 y D el 3, y E queda en el 2. El primero es C."),
q(PRO,"Un cliente quiere comer un aperitivo (snack) y tomar una bebida alcohólica en el bar. ¿Qué puede pedir?","Palomitas y un mojito",["Hamburguesa y una cerveza","Papas fritas y root beer","Pasta y una margarita"],
  "Del menú, solo las palomitas son un aperitivo y el mojito una bebida alcohólica. La hamburguesa y la pasta son platos principales, y la root beer es una bebida sin alcohol.",),
q(PRO,"Matthew fue al zoo a ver una exhibición de aves que no vuelan. Contó 25 aves: 10 kakapos, 5 pingüinos, 9 avestruces y 1 kiwi. 6 comían, 1 descansaba y el resto jugaba junto al estanque. Un niño lanzó piedras al estanque para asustarlas. ¿Cuántas aves volaron a lo alto del árbol del recinto?","Ninguna",["18","7","Todas"],
  "Todas son aves que no vuelan (kakapos, pingüinos, avestruces y kiwis), así que ninguna puede subir volando al árbol. Los números son una distracción."),
q(VER,"Determine la relación lógica entre las palabras «Inferior : Deficiente» y elija el par que sigue la misma lógica.","Cortés : Educado",["Amigo : Enemigo","Elegante : Andrajoso","Vacío : Lleno"],
  "Inferior y deficiente son sinónimos. Cortés y educado también lo son. Los otros pares son antónimos."),
q(DET,"How many words and punctuation marks are different between the two statements? (¿Cuántas palabras y signos de puntuación son diferentes?) Statement A: The ship sank in the turbulent ocean with nine thousand bales of wheat. Statement B: The ship sunk in the turbulent ocean with nine thousand balls of wheat.","Hay 2 diferencias",["No hay diferencias","Hay 3 diferencias","Hay 4 diferencias"],
  "Comparando palabra por palabra: «sank» cambia a «sunk» y «bales» a «balls». El resto, incluido el punto final, es idéntico. Total: 2 diferencias."),
q(LEC,"Un texto explica que en Japón asentir durante una presentación es cortesía y no necesariamente acuerdo, que en Oriente Medio los anfitriones saludan con abrazos y besos y no se da la mano a personas del otro sexo, que en Corea se hace reverencia repetidas veces y que no se debe rechazar una bebida de colegas rusos. ¿Cuál es la idea principal del texto?","Ejemplos de la etiqueta de negocios en distintas culturas",["Descripciones de tabúes culturales de todo el mundo","Razones para no viajar al extranjero","Costumbres molestas de otros países"],
  "Todos los ejemplos se refieren a situaciones de negocios (presentaciones, saludos a colegas, comidas de trabajo) en distintos países, así que el tema es la etiqueta empresarial. «Tabúes» es demasiado amplio y no se ajusta a todos los ejemplos, y las otras dos opciones añaden una valoración negativa que el texto no hace."),
q(CRI,"Un operador móvil lanzó 5G y vende paquetes que cobran según el uso de datos. La directora de experiencia de cliente teme que los clientes superen su límite por el gran ancho de banda del 5G y se decepcionen, y propone datos ilimitados en los paquetes superiores. ¿Cuál es el riesgo principal de la propuesta?","Una caída del margen de beneficio por no poder cobrar extra por el uso muy alto",["Una caída del margen por el mayor costo de los datos ilimitados"],
  "El modelo actual cobra según el uso, así que el uso muy alto genera ingresos adicionales. Con datos ilimitados se pierde ese ingreso en los clientes que más consumen. El costo de red por dato no cambia por ofrecer un plan ilimitado, así que el riesgo principal está en los ingresos que se dejan de cobrar. (Respuesta marcada en la captura original)."),
]
if __name__=='__main__':
    build('TG','data-testgorilla.js','Lógica y aptitudes – TestGorilla. Preguntas extraídas de las capturas de Drive/kiro-acceso/Logic - TestGorilla, resueltas y explicadas.',QS)
