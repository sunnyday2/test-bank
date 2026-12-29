import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from common import q,build
# Preguntas extraídas de las capturas de Drive/kiro-acceso/BairesDev/Problem Solving (18 imágenes, preguntas 2-4 y 6-20 de 20).
# No hay capturas de las preguntas 1 y 5. La pregunta 3 ([2, 20, 4, 8, 300]) se omite: la opción que rompe el patrón
# (números pares) queda fuera de la captura y las tres visibles (22, 600, 602) son pares.
# Opciones: las visibles en cada captura. En la 2 no se ven opciones y en la 19 la correcta está fuera de la captura: se completaron.
SUC="Sucesiones y patrones"; ALG="Álgebra y ecuaciones"; POR="Porcentajes y proporciones"; ARI="Problemas aritméticos"; COM="Conteo y probabilidad"
QS=[
q(SUC,"Identifique el próximo número de la secuencia: 7, 11, 16, 22, 29, ___","37",["35","36","38"],
  "Las diferencias son 4, 5, 6 y 7: aumentan de 1 en 1. La siguiente diferencia es 8, así que 29 + 8 = 37. (La captura no muestra opciones; se agregaron opciones cercanas)."),
q(SUC,"Identifique el próximo número de la secuencia: 4, 16, 64, 256, ___","1024",["1000","512","65536"],
  "Cada término se multiplica por 4 (son potencias de 4: 4¹, 4², 4³, 4⁴). El siguiente es 256 × 4 = 1024. 512 sería multiplicar por 2 y 65536 elevar al cuadrado."),
q(SUC,"Considera los números [12, 24, 9, 3, 300, 39]. ¿Cuál de las siguientes opciones no comparte el mismo patrón?","17",["6","600"],
  "Todos los números de la lista son múltiplos de 3 (la suma de sus cifras es múltiplo de 3). 6 y 600 también lo son. 17 no es divisible por 3 (1 + 7 = 8)."),
q(SUC,"Identifique el número que falta en la secuencia: 100, 93, 84, 73, ___, 45","60",["59","63"],
  "Las diferencias son 7, 9 y 11: aumentan de 2 en 2. Siguen 13 y 15: 73 − 13 = 60 y 60 − 15 = 45, lo que confirma la respuesta."),
q(SUC,"Identifique el próximo número de la secuencia: 6, 3, 12, 9, 36, 33, ___","132",["81","30","39"],
  "Se alternan dos operaciones: restar 3 y multiplicar por 4 (6 − 3 = 3, 3 × 4 = 12, 12 − 3 = 9, 9 × 4 = 36, 36 − 3 = 33). Toca multiplicar: 33 × 4 = 132."),
q(ALG,"Seleccione la expresión matemática para: «Un número incrementado en 17 es 30».","x + 17 = 30",["x + 17 + 30","17x = 30","x + 17/30","Ninguna de las anteriores"],
  "«Un número» es x, «incrementado en 17» es x + 17 y «es 30» es = 30. 17x significa multiplicar por 17, y las otras opciones no son una igualdad o dividen por 30."),
q(ALG,"Juan eligió 4 números. El promedio de los 4 números es 9. Si 3 de ellos son 5, 9 y 12, ¿cuál es el cuarto número?","10",["13","9"],
  "Si el promedio de 4 números es 9, su suma es 4 × 9 = 36. Los tres conocidos suman 5 + 9 + 12 = 26, así que el cuarto es 36 − 26 = 10."),
q(ALG,"Martín tiene una lata vacía. Si la llena completamente con arena, todo pesa 780 gramos. Si solo la llena con arena hasta la mitad, todo pesa 590 gramos. ¿Cuánto pesa la lata vacía?","400 g",["780 g","590 g","0 g"],
  "La diferencia entre lata llena y medio llena es media lata de arena: 780 − 590 = 190 g. La arena completa pesa 2 × 190 = 380 g, así que la lata vacía pesa 780 − 380 = 400 g. Comprobación: 400 + 190 = 590."),
q(ALG,"Pablo tiene 20 años. Su edad es cuatro veces la de su hermana. ¿Qué edad va a tener Pablo cuando tenga el doble de años que su hermana?","30",["25","32"],
  "La hermana tiene 20 / 4 = 5 años, así que Pablo le lleva 15 años, y esa diferencia no cambia. Si Pablo tiene el doble que ella, la diferencia (15) es igual a la edad de la hermana: ella tendrá 15 y Pablo 30."),
q(POR,"El presupuesto para comida de Pablo es el 30 % del presupuesto que tiene para pagar el alquiler. Si su presupuesto para comida es de $225, ¿cuál es su presupuesto para el alquiler?","$750",["$525","$67"],
  "0,30 × alquiler = 225, así que alquiler = 225 / 0,30 = 750. $67 sería calcular el 30 % de 225, y $525 sumar en lugar de dividir."),
q(POR,"Karina paga $43 por mes en un gimnasio. El año pasado pagaba $40 por mes. ¿Cuál es el porcentaje de aumento de la cuota?","7,5 %",["6 %","7 %","6,9 %"],
  "El aumento es 43 − 40 = $3. Se calcula sobre el valor anterior: 3 / 40 = 0,075 = 7,5 %. 6,9 % sería dividir por el precio nuevo (3 / 43), lo cual no es correcto para un aumento."),
q(ARI,"Ramón puede comprar una bicicleta en 12 cuotas de $88 o en un único pago de $780. ¿Cuánto ahorra si la compra en un único pago?","$276",["$200","$1056","$76"],
  "En cuotas paga 12 × 88 = $1056. El ahorro es 1056 − 780 = $276. $1056 es el total en cuotas, no el ahorro."),
q(ARI,"Juan vende 20 vasos de limonada a 10 centavos. Si sube el precio a 20 centavos, estima que venderá solo 15 vasos. ¿Cuánto dinero más gana si cobra 20 centavos?","$1",["$2","$3"],
  "A 10 centavos gana 20 × 0,10 = $2. A 20 centavos gana 15 × 0,20 = $3. La diferencia es $3 − $2 = $1."),
q(ARI,"¿Cuántos números enteros positivos menores que 904 son divisibles por 3?","301",["300","101","100"],
  "Los múltiplos de 3 menores que 904 van de 3 a 903 (903 = 3 × 301). Hay tantos como enteros de 1 a 301: 301."),
q(COM,"En un torneo de fútbol participan 4 equipos y todos juegan contra todos exactamente una vez. ¿Cuántos partidos se juegan en total?","6",["12","3"],
  "Cada partido es un par de equipos: C(4,2) = 4 × 3 / 2 = 6 (AB, AC, AD, BC, BD, CD). 12 contaría cada partido dos veces (ida y vuelta)."),
q(COM,"Si lanzo 2 dados, ¿cuál es la probabilidad de que sumen 7?","1/6 (aprox. 16,67 %)",["1","0,5","10 %"],
  "Hay 6 × 6 = 36 resultados posibles y 6 suman 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1). La probabilidad es 6/36 = 1/6 ≈ 16,67 %. (La opción correcta queda fuera de la captura; se escribió con el resultado calculado)."),
q(COM,"José escribió todos los números del 1 al 30. ¿Cuántas veces escribió el dígito 1?","13",["10","11","12"],
  "Como unidad aparece en 1, 11 y 21 (3 veces). Como decena aparece en 10 a 19 (10 veces). Total: 3 + 10 = 13. El 11 cuenta dos veces, una en cada posición."),
]
if __name__=='__main__':
    build('BD','data-bairesdev.js','Resolución de problemas – BairesDev. Preguntas extraídas de las capturas de Drive/kiro-acceso/BairesDev/Problem Solving, resueltas y explicadas.',QS)
