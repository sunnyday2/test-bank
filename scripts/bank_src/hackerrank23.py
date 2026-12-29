import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from common import q,build
sys.setrecursionlimit(100000)
# Carpeta Drive/kiro-acceso/Hacker Rank (23people): 8 capturas de una prueba de HackerRank de InterSystems (preguntas 11 a 15 del lenguaje
# «Grid»), y la subcarpeta «Assessment for 23people» con 7 capturas: un problema de Kotlin (let / also), 4 ejercicios de código recursivo
# (paréntesis balanceados, CountPairs, función de Sudán y de Ackermann) y una lista de PDF sin preguntas.
# Las capturas NO muestran respuestas marcadas. Las respuestas de Grid se obtuvieron ejecutando a mano cada programa con las reglas del
# enunciado (comprobadas con los ejemplos del propio enunciado). Los ejercicios de código no tienen opciones: se convirtieron en preguntas
# de «¿qué devuelve la función?», con los valores calculados ejecutando una implementación de referencia. Las preguntas de Kotlin se basan
# en la explicación que aparece en la captura (traducida).
GRID="Lenguaje Grid (InterSystems)"
KOT="Kotlin: let y also"
REC="Recursión: ejercicios de código"
TABLA="""Comandos hasta el momento
@        Termina el programa
0-9      Inserta ese dígito como un nuevo elemento en la pila
.        Extrae el elemento cabecera de la pila y lo muestra como un número seguido de un espacio
$        Extrae el elemento cabecera de la pila y lo descarta
:        Duplica el elemento cabecera en la pila
+ * - / %  Extrae dos elementos de la cabecera, hace la operación e introduce el resultado
         (el orden de los operandos: 72- es 5; 72/ es 3; 72% es 1)
"        Pone Grid en modo cadena hasta el siguiente " (el código ASCII de cada carácter se inserta en la pila)
,        Extrae el elemento cabecera y muestra el carácter con ese código ASCII
< ^ > v  Cambia la ejecución de comandos a la dirección indicada
↑ ↓ ← →  Si el elemento cabecera de la pila es cero, va en dirección contraria a la flecha;
         en cualquier otro caso (no cero) va en la dirección de la flecha.
         (La pila vacía entrega un 0 cuando un comando quiere extraer o mirar la cabecera.)"""
ESQ="""0 > cuerpo v
            >$ ramaUno v
    > condición ↑
            >$ ramaDos v
^                      <"""
def code(extra=""): return TABLA+("\n\n"+extra if extra else "")
NOTA_COND=" La flecha condicional solo mira la cabecera (no la extrae), por eso cada rama empieza con $ para descartar el valor de la condición."
QS=[
q(GRID,"En el esquema de abajo, ¿qué código se pone en la «condición» para comprobar si el número es múltiplo de 7? (El número debe seguir en la pila para que lo use el resto del programa.)",
  ":7%",["%7","7%","7%1-",":%7"],
  ":  duplica el número n; 7 lo coloca encima y %  calcula n % 7, dejando en la pila n y el resto. Si el resto es 0 (múltiplo de 7) la flecha va en dirección contraria; si no, en su dirección. «7%» consumiría el número; «%7» calcularía n % n antes de apilar el 7; «:%7» hace lo mismo; y «7%1-» consume n y además resta 1 al resto."+NOTA_COND+" Respuesta deducida con las reglas del enunciado (la captura no la marca).",
  code(ESQ)),
q(GRID,"En el mismo esquema, ¿qué código se pone en la ramaUno (después del comando $) para mostrar el número en la salida sin perderlo de la pila?",
  ":.",[":,",".",".:",","],
  "Después del $ la cabecera es el número. «:» lo duplica y «.» extrae la copia y la muestra como número (con un espacio), así el original sigue en la pila. «.» solo lo consumiría. «,» y «:,» muestran el carácter cuyo código ASCII es ese número, no el número. «.:» imprime el número y luego duplica lo que quede (la pila podría estar vacía). Respuesta deducida con las reglas del enunciado."+NOTA_COND,
  code(ESQ)),
q(GRID,"En el mismo esquema, ¿cuáles DOS (2) de estas opciones serían un código válido para la ramaDos (después del comando $) para mostrar en la salida la palabra «buzz»?",
  ['"zzub",,,,','"b","u","z","z",'],['"buzz",,,,','"z","z","u","b",','91+8*."uzz",,,'],
  "Las cadenas apilan los caracteres en orden y «,» extrae desde la cabecera. «\"zzub\",,,,» apila z,z,u,b: la cabecera es b, así que imprime b,u,z,z. «\"b\",\"u\",\"z\",\"z\",» apila e imprime cada carácter al momento: b,u,z,z. «\"buzz\",,,,» imprime zzub (al revés), igual que «\"z\",\"z\",\"u\",\"b\",». «91+8*.\"uzz\",,,» imprime «80 » y luego «zzu». Respuesta deducida ejecutando cada opción.",
  code(ESQ)),
q(GRID,"En Grid, la pila vacía entrega un 0 cuando un comando quiere extraer, mirar o acceder a la cabecera. ¿Cuál es la salida de este programa?",
  "ih0",["ih","h0","hi","0hi"],
  "El string \"hi\" apila h (104) e i (105). Las dos comas imprimen i y luego h, de ahí «ih». Después v baja hasta > y la ejecución llega a la flecha ↑ con la pila vacía: la cabecera es 0, así que va en dirección contraria (hacia abajo) hasta el punto (.), que extrae el 0 de la pila vacía y lo muestra («0 »), y @ termina. Salida: ih0. Respuesta deducida con las reglas del enunciado.",
  code('"hi" ,, v    @\n         >    ↑\n              .\n              @')),
q(GRID,"El enunciado indica que el carácter con código ASCII 0 se escribe \\x00 y que la pila vacía entrega 0. ¿Cuál es la salida de este código?",
  "hello\\x00",["hello","hello0","hell","he"],
  "«\"olleh\"» apila o,l,l,e,h. v baja a > y cada vuelta del bucle imprime dos caracteres con «,,» y vuelve por ↑ y < mientras la cabecera no sea 0: h,e → l,l → o y, como la pila ya está vacía, el segundo «,» imprime el carácter 0 (\\x00). La flecha ↑ ve entonces 0, va en dirección contraria (abajo) y @ termina. Salida: hello\\x00. Respuesta deducida con las reglas del enunciado, que concuerdan con los dos ejemplos del propio enunciado.",
  code('"olleh"   v          <\n          >   , ,    ↑\n                      @')),
q(KOT,"Mira este código de Kotlin. ¿Qué imprime println(configs) y por qué?\n\ndata class Config(var retries: Int = 0)\nfun main() {\n    val configs = mutableListOf<Any>()\n    configs.add(\n        Config().let { it.retries = 3 }\n    )\n    println(configs)\n}",
  "[kotlin.Unit], porque let devuelve el resultado de la lambda y su última línea es una asignación, que vale Unit",
  ["[Config(retries=3)], porque let devuelve el objeto original","[Config(retries=0)], porque let trabaja con una copia del objeto","No compila, porque una asignación no puede ser la última línea de una lambda"],
  "let devuelve lo que devuelve la lambda. La última línea, it.retries = 3, es una asignación y en Kotlin eso es Unit, así que a la lista se agrega kotlin.Unit en vez del Config. Compila sin problema porque la lista es de tipo Any."),
q(KOT,"En el código anterior se quiere configurar el objeto Config y conservarlo en la lista. ¿Qué cambio lo corrige?",
  "Usar also en lugar de let: Config().also { it.retries = 3 }",
  ["Usar let con return: Config().let { return it.retries = 3 }","Cambiar mutableListOf<Any> por mutableListOf<Config>","Usar Config().let { it.retries }"],
  "also ejecuta el bloque y devuelve el objeto original, ideal para configurarlo y seguir usándolo. let se reserva para transformar un valor y usar lo que devuelve la lambda. Cambiar el tipo de la lista no resuelve nada: seguiría añadiéndose Unit y ni siquiera compilaría."),
]
# ---------- ejercicios de código convertidos en preguntas de salida ----------
def sudan(n,x,y):
    if n==0: return x+y
    if y==0: return x
    s=sudan(n,x,y-1)
    return sudan(n-1,s,s+y)
def ack(m,n):
    if m==0: return n+1
    if n==0: return ack(m-1,1)
    return ack(m-1,ack(m,n-1))
def pairs(s): return sum(1 for i in range(len(s)-2) if s[i]==s[i+2])
def bal(s):
    st=[];P={')':'(',']':'[','}':'{'}
    for c in s:
        if c in '([{': st.append(c)
        elif not st or st.pop()!=P[c]: return False
    return not st
assert sudan(0,5,10)==15 and sudan(1,2,0)==2 and ack(1,2)==4 and ack(0,2)==3 and pairs("AxAxA")==3
assert bal("([])") and bal("{(([]))}") and not bal("([)]")
def opts(vals,right):
    vals=[v for v in dict.fromkeys(vals) if v!=right and v>=0]
    return [str(v) for v in vals][:3]
def sq(n,x,y):
    r=sudan(n,x,y); return q(REC,"Función de Sudán: F(0,x,y) = x + y; F(n+1,x,0) = x; F(n+1,x,y+1) = F(n, F(n+1,x,y), F(n+1,x,y)+y+1). ¿Cuánto vale F(%d, %d, %d)?"%(n,x,y),str(r),opts([r+1,r-1,x+y,x,r*2,r+2],r),
  "Se aplica la definición de forma recursiva, desde el caso base hacia arriba. El resultado se comprobó ejecutando una implementación recursiva de referencia.")
def aq(m,n):
    r=ack(m,n); return q(REC,"Función de Ackermann–Péter: A(0,n) = n + 1; A(m+1,0) = A(m,1); A(m+1,n+1) = A(m, A(m+1,n)). ¿Cuánto vale A(%d, %d)?"%(m,n),str(r),opts([r+1,r-1,m+n,m*n+1,r+2,r*2],r),
  "Se expande la definición: A(1,n) = n+2, A(2,n) = 2n+3 y A(3,n) = 2^(n+3) - 3. El resultado se comprobó ejecutando una implementación recursiva de referencia.")
def pq(s):
    r=pairs(s); return q(REC,"Un par es una pareja de caracteres iguales separados por exactamente otro carácter (los pares se pueden superponer; en «AxAxA» hay tres: dos «AxA» y un «xAx»). ¿Cuántos pares tiene «%s»?"%s,str(r),opts([r+1,r-1,r+2,0,len(s)-2],r),
  "Se cuenta cada posición i en que s[i] == s[i+2]. Resultado comprobado con una implementación de referencia.")
def bq(s):
    r=bal(s); R="true" if r else "false"
    return q(REC,"Una función recursiva debe devolver true si los paréntesis, corchetes y llaves de un string están balanceados (bien cerrados y en el orden correcto) y false si no. ¿Qué devuelve para «%s»?"%s,R,["false" if r else "true"],
  "Cada símbolo de cierre debe corresponder al último símbolo de apertura que sigue abierto (comportamiento de pila). Resultado comprobado con una implementación de referencia.")
QS+=[sq(1,2,1),sq(1,3,2),sq(2,1,1),aq(2,3),aq(3,2),aq(2,2),pq("AxAxA"),pq("abcbd"),pq("aaaa"),pq("xyz"),bq("({([])})"),bq("([)]"),bq("{(([]))}"),bq("(()]")]
QS.append(q(REC,"Según el texto del ejercicio, ¿qué ilustra la función de Ackermann?",
  "Que no todas las funciones totales computables son recursivas primitivas",
  ["Que toda función recursiva primitiva es no computable","Que todas las funciones computables crecen de forma lineal","Que las funciones recursivas siempre terminan en un paso"],
  "El texto dice que todas las funciones recursivas primitivas son totales y computables, pero que Ackermann es total y computable sin ser recursiva primitiva (la de Sudán, de 1927, fue la primera con esa propiedad)."))
QS.append(q(REC,"Para decidir si un string de paréntesis, corchetes y llaves está balanceado, ¿qué estructura de datos se usa (de forma explícita o con la pila de llamadas de la recursión)?",
  "Una pila (LIFO)",["Una cola (FIFO)","Un árbol binario de búsqueda","Una tabla hash"],
  "El último símbolo abierto debe ser el primero en cerrarse, es decir, comportamiento LIFO. La recursión usa la pila de llamadas para lo mismo."))
if __name__=='__main__':
    build('HR23','data-hackerrank23.js','Prueba HackerRank (23people): Grid de InterSystems, Kotlin y ejercicios recursivos. Capturas de Drive/kiro-acceso/Hacker Rank (23people). Generado por scripts/bank_src/hackerrank23.py',QS)
