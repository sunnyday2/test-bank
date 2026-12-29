import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from common import q,build
# Carpeta Drive/kiro-acceso/BairesDev Java/Java Proficiency Test: 34 capturas de la prueba de Java de BairesDev (18 preguntas; cada una tiene
# 1 o 2 capturas con el listado de opciones desplazado). Faltan las capturas de la pregunta 11 y de la parte superior de la 4. En la 10 no
# se ve la cuarta opción, así que se usan las opciones visibles.
# Respuestas: las marcadas con un círculo rojo en las capturas (o la opción seleccionada) y comprobadas contra el comportamiento real de Java.
# Hay una diferencia: en la pregunta 16 el círculo rojo está en «Compilation error», pero el código compila y falla en ejecución
# (IllegalStateException); la captura muestra las comillas duplicadas ""A"" (artefacto de la plataforma, igual que ""final"" en la pregunta 1
# y "" "" en la 18, donde el círculo sí coincide con la lectura sin duplicar), así que se usó la respuesta real, Runtime error.
OOP="Java: lenguaje y programación orientada a objetos"
CON="Java: hilos, serialización y JVM"
COL="Java: colecciones, streams y comparadores"
QS=[
q(OOP,"¿Para qué se usa la palabra reservada «final» en Java? (Seleccione todas las que correspondan.)",
  ["Para evitar que un método sea sobrescrito en una subclase","Para evitar que una clase sea extendida (heredada)"],
  ["Para hacer abstracta una clase","Para evitar que se modifique un objeto referenciado por una variable","Para permitir que un método se herede sin implementación"],
  "final en un método impide sobrescribirlo, en una clase impide crear subclases y en una variable impide reasignarla. Pero en una variable de referencia solo bloquea cambiar a qué objeto apunta: el contenido del objeto sí se puede modificar (por eso esa opción es falsa). Heredar sin implementación es lo contrario: un método abstracto."),
q(OOP,"Para comparar si el contenido de dos strings en las variables «one» y «two» es igual, ¿qué se escribe?","if (one.equals(two)) ...",
  ["if (one == two) ...","if (one eq two) ...","if ((one-two) == 0) ..."],
  "equals compara el contenido de los objetos String. == compara referencias (si son el mismo objeto), eq no existe en Java y no se pueden restar Strings."),
q(CON,"¿Qué es «Serializable» en Java?","Una interfaz (marcadora) que indica que los objetos de una clase se pueden convertir en una secuencia de bytes",
  ["Una clase","Un paquete","Una colección"],
  "java.io.Serializable es una interfaz sin métodos (marcadora). Las clases que la implementan pueden serializarse, por ejemplo con ObjectOutputStream."),
q(OOP,"Integer a = new Integer(3); Integer b = new Integer(3); ¿Qué ocurre al evaluar if (a == b)?","False",["True","Runtime Exception"],
  "new Integer(3) crea dos objetos distintos, y == compara referencias, no valores, así que el resultado es false (para comparar valores se usa equals). Con Integer.valueOf(3) o con autoboxing, los valores pequeños (-128 a 127) sí se reutilizan del caché y darían true."),
q(CON,"¿Qué método se debe sobrescribir al extender la clase Thread?","run()",["init()","start()","execute()"],
  "run() contiene el código que ejecuta el hilo. start() es el que se invoca para iniciarlo y no se sobrescribe. init() y execute() no existen en Thread."),
q(CON,"Si el código Java compiló correctamente, ¿por qué podría aparecer un NoSuchMethodError en tiempo de ejecución?","Porque se cargó una clase diferente a la usada al compilar (por ejemplo, otra versión sin ese método)",
  ["La clase no se cargó","El método se cambió en tiempo de ejecución","Falta el archivo jar que contiene la clase","Se intenta acceder por reflexión a un método que no existe"],
  "NoSuchMethodError ocurre cuando el código compilado contra una versión de la clase se ejecuta con otra que ya no tiene el método. Una clase faltante da NoClassDefFoundError o ClassNotFoundException, y el acceso por reflexión a un método inexistente lanza NoSuchMethodException (no Error)."),
q(CON,"Cuando se compila una página JSP, ¿en qué se transforma?","Servlet",["Applet","Application","Mailet"],
  "El contenedor web traduce cada JSP a una clase Java que extiende HttpServlet, la compila y la ejecuta como servlet."),
q(CON,"¿Qué método hay que invocar para ejecutar un hilo?","start()",["run()","init()","begin()"],
  "start() crea el nuevo hilo del sistema y hace que ejecute run() en él. Llamar directamente a run() ejecuta el código en el hilo actual, sin concurrencia."),
q(OOP,"¿Cuál de estas afirmaciones es verdadera para una clase anónima?","Es una clase cuya definición aparece después de la expresión new",
  ["Es una clase cuya definición está dentro de la definición de otra clase","Es una clase en la que uno o más métodos están declarados pero no definidos","Ninguna de las anteriores"],
  "Una clase anónima se declara e instancia en una sola expresión: new Tipo() { ... }. La definida dentro de otra clase es una clase anidada o interna, y la que tiene métodos sin implementación es abstracta."),
q(CON,"¿Cómo se evita que una variable miembro sea serializada?","Declarándola transient",["Haciéndola private","Haciéndola volatile"],
  "Los campos transient se omiten en la serialización por defecto y, al deserializar, quedan con su valor por defecto (0, null, false). private y volatile no influyen en la serialización."),
q(OOP,"¿Cómo debe ser el constructor de una clase singleton?","private",["public","protected","anonymous","synchronized"],
  "Un constructor privado impide que otras clases creen instancias con new. La clase expone su única instancia mediante un método estático. anonymous y synchronized no son modificadores de acceso válidos para constructores (synchronized ni siquiera se permite)."),
q(OOP,"¿Cuál es el orden correcto de los modificadores de acceso en Java, del más restrictivo al menos restrictivo?","private, default, protected, public",
  ["private, protected, public, default","default, private, protected, public","private, protected, default, public","private, default, public, protected"],
  "private: solo la propia clase. default (sin modificador): el mismo paquete. protected: el mismo paquete y las subclases. public: todas las clases."),
q(OOP,"¿Cuál de estas es una diferencia entre String y StringBuffer?","StringBuffer es mutable y String no",
  ["StringBuffer está pensado para comunicaciones","StringBuffer lo provee un proveedor externo","StringBuffer extiende a String","Ninguna de las anteriores"],
  "String es inmutable: cada modificación crea otro objeto. StringBuffer se puede modificar en el mismo objeto (append, insert, delete) y sus métodos están sincronizados. String es final, así que nadie puede extenderla."),
q(COL,"Si una instancia de una clase se usará como clave de un HashMap, ¿qué métodos de la clase Object se deben sobrescribir? (Seleccione todas las que correspondan.)",
  ["equals(Object o)","hashCode()"],["toString()","notify()","getClass()"],
  "HashMap usa hashCode() para elegir el bucket y equals() para comparar claves dentro del bucket. Deben ser coherentes: objetos iguales deben tener el mismo hashCode. toString solo da una representación en texto, y notify y getClass son finales (no se pueden sobrescribir)."),
q(COL,"¿Cuál es el resultado de ejecutar este código?","Runtime error (IllegalStateException)",
  ["AB","ABAB","Compilation error","No output"],
  "El código compila. El primer forEach imprime AB y consume el stream. El segundo forEach lanza IllegalStateException («stream has already been operated upon or closed»), porque un stream solo se puede recorrer una vez. En la captura el círculo rojo estaba en «Compilation error», que solo sería cierto si las comillas dobles duplicadas que se ven fueran parte del código real (es un artefacto de la plataforma, como ocurre en la pregunta 1). Respuesta verificada con el comportamiento de Java.",
  'public class Test {\n  public static void main(String[] args) {\n    List list = new LinkedList<>();\n    list.add("A");\n    list.add("B");\n    Stream s = list.stream();\n    s.forEach(System.out::print);\n    s.forEach(System.out::print);\n  }\n}'),
q(COL,"¿Cuál de las siguientes declara un Comparator en el que todos los objetos se consideran iguales?","Comparator comp = (c1, c2) -> 0;",
  ["Comparator comp = (c1) -> 0;","Comparator comp = (c1) -> {0};","Comparator comp = (c1, c2) -> {0};","Ninguna de las anteriores"],
  "Comparator.compare recibe dos parámetros y devuelve un int; devolver siempre 0 significa «iguales». Con un solo parámetro no corresponde al método compare, y un bloque {0} sin return no es válido (tendría que ser { return 0; })."),
q(COL,"¿Cuál es el resultado de ejecutar este código?","1.2 5.4",["1.2 1.2","5.4","Runtime error","Ninguna de las anteriores"],
  "sorted() ordena el stream sin modificar la lista, y findFirst() toma el menor: 1.2. list.get(0) sigue siendo 5.4 porque la lista original no cambió. Se imprime «1.2 5.4». En la captura se ve con comillas duplicadas (artefacto de la plataforma); el círculo rojo coincide con esta respuesta.",
  'public class Test {\n  public static void main(String[] args) {\n    List<Double> list = new ArrayList<>();\n    list.add(5.4);\n    list.add(1.2);\n    Optional<Double> opt = list.stream().sorted().findFirst();\n    System.out.print(opt.get() + " " + list.get(0));\n  }\n}'),
]
if __name__=='__main__':
    build('BJAVA','data-bairesdev-java.js','Java Proficiency Test (BairesDev): 17 preguntas extraídas de las capturas de Drive/kiro-acceso/BairesDev Java. Generado por scripts/bank_src/bairesdev_java.py',QS)
