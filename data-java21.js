// Prueba "Java 21": preguntas originales. Formato igual que data-softserve.js. code = programa completo (compilado y ejecutado con JDK, --release 21).
const JV21_Q = [
{q:"What is printed by the following program?",code:String.raw`record Point(int x, int y) {}

public class Main {
    public static void main(String[] args) {
        System.out.println(new Point(1, 2));
    }
}`,o:["Point@1b6d3586","Point[x=1, y=2]","Point(x=1, y=2)","Point{x=1, y=2}"],c:[1],n:"Un record genera toString() con el formato NombreRecord[componente=valor, ...]."},
{q:"What is printed by the following program?",code:String.raw`record Point(int x, int y) {}

public class Main {
    public static void main(String[] args) {
        Point a = new Point(1, 2);
        Point b = new Point(1, 2);
        System.out.println(a.equals(b) + " " + (a == b));
    }
}`,o:["true true","true false","false false","false true"],c:[1],n:"equals() de un record compara componente a componente; == compara referencias y son dos objetos distintos."},
{q:"Which statement about Java records is correct?",o:["A record class is implicitly final and cannot be extended","A record can extend an abstract class","A record can declare additional non-static instance fields outside its header","The fields of a record are private but not final, so setters can be added"],c:[0],n:"Los records son implícitamente final, extienden java.lang.Record y no permiten campos de instancia extra; sus campos son private final."},
{q:"What is printed by the following program?",code:String.raw`record Range(int lo, int hi) {
    Range {
        if (lo > hi) {
            int t = lo; lo = hi; hi = t;
        }
    }
}

public class Main {
    public static void main(String[] args) {
        System.out.println(new Range(5, 2));
    }
}`,o:["Range[lo=5, hi=2]","Range[lo=2, hi=5]","Compilation fails: a compact constructor cannot assign to the parameters","Compilation fails: the fields lo and hi are not assigned"],c:[1],n:"En un constructor compacto se pueden reasignar los parámetros; al final el compilador asigna los campos con los valores de los parámetros."},
{q:"Which statements about records are true?",m:true,o:["A record can implement interfaces","The accessor for a component x is named x(), not getX()","A record can extend another record","A record can declare a non-static instance field that is not a component"],c:[0,1],n:"Los records pueden implementar interfaces y su accesor se llama igual que el componente. No pueden extender clases ni declarar campos de instancia adicionales."},
{q:"What happens when the following code is compiled and run?",code:String.raw`sealed interface Shape permits Circle, Square, Tri {}
record Circle(double r) implements Shape {}
record Square(double s) implements Shape {}
record Tri(double b, double h) implements Shape {}

public class Main {
    static String name(Shape s) {
        return switch (s) {
            case Circle c -> "circle";
            case Square q -> "square";
        };
    }
    public static void main(String[] args) {
        System.out.println(name(new Square(2)));
    }
}`,o:["It prints square","Compilation fails because the switch expression does not cover all permitted subtypes","It prints square, and a MatchException is thrown only for Tri at run time","It prints null"],c:[1],n:"Con una interfaz sealed el switch debe ser exhaustivo; falta Tri y no hay default, por lo que no compila."},
{q:"Given the following declarations, which one causes a compile-time error?",code:String.raw`sealed class A permits B, C, D, E {}
final class B extends A {}
sealed class C extends A permits F {}
final class F extends C {}
non-sealed class D extends A {}
class E extends A {}

public class Main {
    public static void main(String[] args) {}
}`,o:["final class B extends A {}","sealed class C extends A permits F {}","non-sealed class D extends A {}","class E extends A {}"],c:[3],n:"Una subclase directa de una clase sealed debe declararse final, sealed o non-sealed."},
{q:"What is printed by the following program?",code:String.raw`public class Main {
    public static void main(String[] args) {
        Object o = "hello";
        if (!(o instanceof String s)) {
            return;
        }
        System.out.println(s.length());
    }
}`,o:["0","5","Compilation fails: s is not in scope after the if statement","ClassCastException"],c:[1],n:"Como el if termina con return cuando el patrón no coincide, s queda definida (flow scoping) después del if."},
{q:"What is printed by the following program?",code:String.raw`public class Main {
    static String f(Object o) {
        return switch (o) {
            case null -> "null";
            case Integer i when i > 10 -> "big";
            case Integer i -> "int";
            case String s -> "str";
            default -> "other";
        };
    }
    public static void main(String[] args) {
        System.out.println(f(5) + "," + f(50) + "," + f("x") + "," + f(null) + "," + f(2.0));
    }
}`,o:["int,big,str,null,other","int,int,str,null,other","big,big,str,null,other","NullPointerException is thrown at f(null)"],c:[0],n:"Los guards (when) filtran cada caso; case null se admite explícitamente en Java 21, y 2.0 (Double) cae en default."},
{q:"What happens when the following code is compiled?",code:String.raw`public class Main {
    static String f(Object o) {
        return switch (o) {
            case Integer i -> "int";
            case Integer i when i > 10 -> "big";
            default -> "other";
        };
    }
    public static void main(String[] args) {
        System.out.println(f(50));
    }
}`,o:["It compiles and prints int","It compiles and prints big","Compilation fails because the second label is dominated by the first","Compilation fails because a guard cannot be used with Integer"],c:[2],n:"Un caso más específico no puede ir después de uno más general que ya lo cubre: error de dominancia."},
{q:"What is printed by the following program?",code:String.raw`public class Main {
    public static void main(String[] args) {
        String s = null;
        try {
            switch (s) {
                case "a" -> System.out.println("A");
                default -> System.out.println("other");
            }
        } catch (NullPointerException e) {
            System.out.println("NPE");
        }
    }
}`,o:["A","other","NPE","Nothing is printed"],c:[2],n:"Un switch sobre un selector null lanza NullPointerException salvo que exista un case null."},
{q:"What is printed by the following program?",code:String.raw`record Pair(Object a, Object b) {}

public class Main {
    public static void main(String[] args) {
        Object o = new Pair("x", new Pair(1, 2));
        if (o instanceof Pair(String s, Pair(Integer a, Integer b))) {
            System.out.println(s + (a + b));
        } else {
            System.out.println("no match");
        }
    }
}`,o:["x12","x3","no match","Compilation fails: nested record patterns are not allowed"],c:[1],n:"Los record patterns se pueden anidar; a + b son Integer sumados (1+2=3) antes de concatenar con s."},
{q:"What is printed by the following program?",code:String.raw`record Point(int x, int y) {}

public class Main {
    static String kind(Object o) {
        return switch (o) {
            case Point(var x, var y) when x == y -> "diag";
            case Point p -> "point";
            default -> "other";
        };
    }
    public static void main(String[] args) {
        System.out.println(kind(new Point(3, 3)) + "," + kind(new Point(1, 2)) + "," + kind("p"));
    }
}`,o:["diag,diag,other","diag,point,other","point,point,other","diag,point,point"],c:[1],n:"El primer caso exige x == y; Point(1,2) pasa al segundo caso y la cadena cae en default."},
{q:"What is printed by the following program? (| replaces each line break)",code:String.raw`public class Main {
    public static void main(String[] args) {
        String s = """
            Hello
              World\
            !
            """;
        System.out.println(s.replace("\n", "|"));
    }
}`,o:["Hello|  World!|","Hello|  World|!|","Hello|World!|","Hello|  World!"],c:[0],n:"La barra invertida al final de línea elimina el salto; la indentación común se recorta y el delimitador de cierre en su propia línea deja un salto final."},
{q:"What is the value printed by the following program?",code:String.raw`public class Main {
    public static void main(String[] args) {
        String a = """
                  a
                  b
                """;
        System.out.println(a.length());
    }
}`,o:["4","6","8","10"],c:[2],n:"El delimitador de cierre está 2 espacios a la izquierda del contenido, así que cada línea conserva 2 espacios: '  a\\n  b\\n' = 8 caracteres."},
{q:"Which of the following declarations does NOT compile?",o:["var x = null;","var n = 10;","var list = new java.util.ArrayList<String>();","for (var i = 0; i < 3; i++) { }"],c:[0],n:"var necesita un inicializador del que inferir el tipo; null no tiene tipo."},
{q:"What is printed by the following program?",code:String.raw`public class Main {
    static int f(String day) {
        return switch (day) {
            case "SAT", "SUN" -> 0;
            default -> {
                int n = day.length();
                yield n * 2;
            }
        };
    }
    public static void main(String[] args) {
        System.out.println(f("SUN") + "," + f("MON") + "," + f("FRIDAY"));
    }
}`,o:["0,3,6","0,6,12","6,6,12","0,6,10"],c:[1],n:"Los bloques de un switch expression devuelven el valor con yield: MON tiene 3 letras (6) y FRIDAY 6 letras (12)."},
{q:"What is printed by the following program?",code:String.raw`public class Main {
    public static void main(String[] args) {
        int x = 2;
        switch (x) {
            case 1: System.out.print("1");
            case 2: System.out.print("2");
            case 3: System.out.print("3"); break;
            default: System.out.print("4");
        }
    }
}`,o:["2","23","234","2 and then an error"],c:[1],n:"En la sintaxis clásica con dos puntos hay fall-through hasta el break: se imprime 2 y 3."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> l = Stream.of(1, 2, 3).toList();
        try {
            l.add(4);
            System.out.println(l);
        } catch (Exception e) {
            System.out.println(e.getClass().getSimpleName());
        }
    }
}`,o:["[1, 2, 3, 4]","UnsupportedOperationException","IllegalStateException","ConcurrentModificationException"],c:[1],n:"Stream.toList() (Java 16) devuelve una lista no modificable."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        int size = Stream.of("a", null).toList().size();
        String r;
        try {
            List.of("a", null);
            r = "ok";
        } catch (NullPointerException e) {
            r = "NPE";
        }
        System.out.println(size + " " + r);
    }
}`,o:["2 ok","2 NPE","NPE NPE","1 NPE"],c:[1],n:"Stream.toList() admite null; List.of(...) los rechaza con NullPointerException."},
{q:"What is the result of the following code?",code:String.raw`import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> r = Stream.of(1, 2, 3)
            .<Integer>mapMulti((n, sink) -> {
                for (int i = 0; i < n; i++) sink.accept(n);
            })
            .toList();
        System.out.println(r);
    }
}`,o:["[1, 2, 3]","[1, 2, 2, 3, 3, 3]","[1, 1, 2, 2, 3, 3]","[0, 0, 1, 0, 1, 2]"],c:[1],n:"mapMulti emite cada elemento n veces: 1 una vez, 2 dos veces, 3 tres veces."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        String a = Optional.<String>ofNullable(null).or(() -> Optional.of("b")).get();
        String b = Optional.of("a").map(String::toUpperCase).orElse("z");
        System.out.println(a + b);
    }
}`,o:["bA","aB","bz","NoSuchElementException"],c:[0],n:"or() suministra un Optional alternativo cuando está vacío (Java 9); el segundo Optional contiene 'a' y se convierte en 'A'."},
{q:"Which statement about virtual threads in Java 21 is correct?",o:["A virtual thread is always a daemon thread","A virtual thread maps one-to-one to an operating system thread","Virtual threads must be taken from a fixed-size pool to avoid exhausting memory","Calling setDaemon(false) on a virtual thread makes it keep the JVM alive"],c:[0],n:"Los hilos virtuales son siempre daemon; setDaemon(false) lanza IllegalArgumentException. Se multiplexan sobre pocos hilos de plataforma y no se deben reutilizar en pools."},
{q:"What is printed by the following program?",code:String.raw`import java.util.concurrent.*;

public class Main {
    public static void main(String[] args) {
        try (var ex = Executors.newVirtualThreadPerTaskExecutor()) {
            ex.submit(() -> {
                Thread.sleep(200);
                System.out.println("task");
                return null;
            });
        }
        System.out.println("done");
    }
}`,o:["done","task, then done","done, then task","Nothing is printed"],c:[1],n:"ExecutorService es AutoCloseable desde Java 19: close() espera a que terminen las tareas enviadas, así que 'task' sale antes de 'done'."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> l = new ArrayList<>(List.of(1, 2, 3));
        l.addFirst(0);
        System.out.println(l.reversed() + " " + l.getFirst() + " " + l.getLast());
    }
}`,o:["[3, 2, 1, 0] 0 3","[0, 1, 2, 3] 0 3","[3, 2, 1, 0] 3 0","Compilation fails: List has no addFirst method"],c:[0],n:"SequencedCollection (Java 21) añade addFirst, getFirst, getLast y reversed() a List."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> l = new ArrayList<>(List.of(1, 2, 3));
        List<Integer> r = l.reversed();
        l.add(4);
        System.out.println(r);
    }
}`,o:["[3, 2, 1]","[4, 3, 2, 1]","[1, 2, 3, 4]","ConcurrentModificationException"],c:[1],n:"reversed() devuelve una vista, no una copia; refleja los cambios posteriores de la lista original."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        LinkedHashMap<String, Integer> m = new LinkedHashMap<>();
        m.put("a", 1);
        m.put("b", 2);
        m.putFirst("c", 3);
        System.out.println(m);
    }
}`,o:["{a=1, b=2, c=3}","{c=3, a=1, b=2}","{a=1, c=3, b=2}","Compilation fails: putFirst does not exist"],c:[1],n:"LinkedHashMap implementa SequencedMap en Java 21; putFirst coloca la entrada al inicio."},
{q:"What is printed by the following program?",code:String.raw`public class Main {
    public static void main(String[] args) {
        System.out.println("  hi  ".strip().length() + " " + "ab".repeat(3) + " " + " ".isBlank());
    }
}`,o:["2 ababab true","6 ababab false","2 ababab false","2 aaabbb true"],c:[0],n:"strip() quita espacios de ambos extremos (hi = 2), repeat(3) repite la cadena completa y ' '.isBlank() es true."},
{q:"What is printed by the following program?",code:String.raw`import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        System.out.println(Arrays.toString("a1b22c".splitWithDelimiters("\\d+", 0)));
    }
}`,o:["[a, b, c]","[a, 1, b, 22, c]","[a, 1, b, 2, 2, c]","[1, 22]"],c:[1],n:"String.splitWithDelimiters (Java 21) incluye en el resultado los delimitadores además de los fragmentos."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> a = new ArrayList<>(List.of(1, 2));
        List<Integer> b = List.copyOf(a);
        a.add(3);
        System.out.println(b.size() + " " + a.size());
    }
}`,o:["3 3","2 3","2 2","UnsupportedOperationException"],c:[1],n:"List.copyOf crea una copia inmutable independiente: b no ve el cambio posterior en a."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        try {
            Map<String, Integer> m = Map.of("a", 1, "a", 2);
            System.out.println(m.size());
        } catch (Exception e) {
            System.out.println(e.getClass().getSimpleName());
        }
    }
}`,o:["1","2","IllegalArgumentException","NullPointerException"],c:[2],n:"Map.of rechaza claves duplicadas en tiempo de ejecución con IllegalArgumentException."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        Map<String, Integer> m = new TreeMap<>();
        for (String w : "a b a c b a".split(" ")) {
            m.merge(w, 1, Integer::sum);
        }
        System.out.println(m);
    }
}`,o:["{a=1, b=1, c=1}","{a=3, b=2, c=1}","{a=3, c=1, b=2}","{a=1, b=2, c=3}"],c:[1],n:"merge suma 1 cada vez que la clave existe; TreeMap ordena las claves alfabéticamente."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        var r = Stream.of("aa", "b", "cc", "d", "eee")
            .collect(Collectors.groupingBy(String::length, TreeMap::new, Collectors.counting()));
        System.out.println(r);
    }
}`,o:["{1=2, 2=2, 3=1}","{1=[b, d], 2=[aa, cc], 3=[eee]}","{2=2, 1=2, 3=1}","{1=1, 2=1, 3=1}"],c:[0],n:"groupingBy agrupa por longitud y counting() cuenta los elementos de cada grupo: longitud 1 (b, d), 2 (aa, cc), 3 (eee)."},
{q:"What is printed by the following program?",code:String.raw`import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        String r = Stream.of(1, 2, 3, 4).collect(
            Collectors.teeing(
                Collectors.counting(),
                Collectors.summingInt(x -> x),
                (c, s) -> s + "/" + c));
        System.out.println(r);
    }
}`,o:["4/10","10/4","10/10","2/5"],c:[1],n:"teeing aplica dos colectores y combina los resultados: suma 10, cantidad 4, formateado como s/c."},
{q:"What is printed by the following program?",code:String.raw`import java.util.*;
import java.util.concurrent.*;

public class Main {
    public static void main(String[] args) {
        Map<String, Integer> h = new HashMap<>();
        h.put("a", null);
        String r = "ok";
        try {
            new ConcurrentHashMap<String, Integer>().put("a", null);
        } catch (NullPointerException e) {
            r += " NPE";
        }
        System.out.println(r);
    }
}`,o:["ok","ok NPE","NPE","Compilation fails"],c:[1],n:"HashMap admite valores null; ConcurrentHashMap no admite claves ni valores null y lanza NullPointerException."},
{q:"What is printed by the following program?",code:String.raw`import java.util.concurrent.CompletableFuture;

public class Main {
    public static void main(String[] args) {
        int r = CompletableFuture.supplyAsync(() -> 2)
            .thenApply(x -> x * 3)
            .thenCombine(CompletableFuture.supplyAsync(() -> 4), Integer::sum)
            .join();
        System.out.println(r);
    }
}`,o:["6","10","24","14"],c:[1],n:"2*3 = 6 y thenCombine suma el resultado del otro futuro (4): 10."},
{q:"Several threads must increment a shared counter many times. Which option is both thread-safe and does not require explicit locking?",o:["private volatile int count; ... count++;","private int count; ... count++;","private final AtomicInteger count = new AtomicInteger(); ... count.incrementAndGet();","private Integer count = 0; ... count++;"],c:[2],n:"count++ no es atómico (lee, suma, escribe), ni siquiera con volatile. AtomicInteger usa operaciones CAS atómicas."},
{q:"What is printed by the following program?",code:String.raw`public class Main {
    static class R implements AutoCloseable {
        final String name;
        R(String name) { this.name = name; }
        public void close() { System.out.print("close " + name + " / "); }
    }
    public static void main(String[] args) {
        try (R a = new R("a"); R b = new R("b")) {
            System.out.print("body / ");
            throw new RuntimeException("x");
        } catch (RuntimeException e) {
            System.out.print("catch " + e.getMessage() + " / ");
        } finally {
            System.out.println("finally");
        }
    }
}`,o:["body / close a / close b / catch x / finally","body / close b / close a / catch x / finally","body / catch x / close b / close a / finally","body / catch x / finally / close b / close a"],c:[1],n:"Los recursos se cierran en orden inverso al de declaración y antes de ejecutar catch y finally."},
{q:"What is printed by the following program?",code:String.raw`public class Main {
    static int f() {
        int x = 1;
        try {
            return x;
        } finally {
            x = 2;
        }
    }
    public static void main(String[] args) {
        System.out.println(f());
    }
}`,o:["1","2","3","Compilation fails"],c:[0],n:"El valor de retorno se evalúa antes de ejecutar finally; modificar x después no cambia el valor ya reservado."},
{q:"What happens when the following code is compiled?",code:String.raw`import java.io.*;

public class Main {
    public static void main(String[] args) {
        try {
            new FileReader("a.txt").close();
        } catch (FileNotFoundException | IOException e) {
            System.out.println("error");
        }
    }
}`,o:["It compiles and prints error if the file is missing","Compilation fails because the alternatives in a multi-catch are related by subclassing","Compilation fails because FileReader.close() throws no checked exception","It compiles, but throws at run time if the file is missing"],c:[1],n:"En un multi-catch, las alternativas no pueden ser subclase una de otra: FileNotFoundException es subclase de IOException."},
{q:"What is printed by the following program?",code:String.raw`public class Main {
    public static void main(String[] args) {
        Integer a = 127, b = 127, c = 128, d = 128;
        System.out.println((a == b) + " " + (c == d));
    }
}`,o:["true true","true false","false false","false true"],c:[1],n:"Integer.valueOf cachea los valores de -128 a 127; 128 crea objetos distintos y == compara referencias."},
{q:"What does this code print?",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        try {
            new ArrayList<Integer>().getFirst();
        } catch (Exception e) {
            System.out.println(e.getClass().getSimpleName());
        }
    }
}`,o:["IndexOutOfBoundsException","NoSuchElementException","NullPointerException","EmptyStackException"],c:[1],n:"A diferencia de get(0), getFirst() de SequencedCollection lanza NoSuchElementException si la lista está vacía."}
];

const JV21_E = [
["Es el formato de Object.toString() por defecto; un record lo sobrescribe.","El toString() generado usa el formato NombreRecord[componente=valor, ...]. Es la respuesta.","Es un formato inventado; el real usa corchetes.","Es un formato típico de Lombok o de otros IDEs, no el del record."],
["Con equals() es true, pero == compara referencias y son dos objetos distintos, así que no puede ser true.","equals() compara componente a componente (true) y == compara referencias (false). Es la respuesta.","equals() del record devuelve true cuando los componentes coinciden.","== no puede ser true con dos new distintos, y equals() no es false."],
["Los records son implícitamente final y no se pueden extender. Es la respuesta.","Un record ya extiende java.lang.Record, así que no puede extender otra clase.","Un record no admite campos de instancia fuera de la cabecera; solo estáticos.","Sus campos son private final y no se pueden añadir setters que los modifiquen."],
["Es el valor sin normalizar; el constructor compacto intercambia los parámetros.","Como lo > hi, el constructor compacto los intercambia y después se asignan a los campos. Es la respuesta.","En un constructor compacto sí se pueden reasignar los parámetros.","En un constructor compacto los campos se asignan automáticamente al final."],
["Un record puede implementar interfaces. Es correcta.","El accesor se llama x(), sin prefijo get. Es correcta.","Un record no puede extender ninguna clase, ni siquiera otro record.","Los records no admiten campos de instancia distintos de sus componentes."],
["Imprimiría square solo si el switch fuera exhaustivo, pero falta Tri.","El switch no cubre Tri y no tiene default, por lo que no compila. Es la respuesta.","La exhaustividad se comprueba en compilación; el código no llega a ejecutarse.","El código no compila, así que no imprime nada."],
["B es final: es válido.","C es sealed con su propio permits (F): es válido.","D es non-sealed: es válido.","E no es final, sealed ni non-sealed: error de compilación. Es la respuesta."],
["length() de 'hello' es 5, no 0.","Si el patrón no coincide el método retorna, por lo que s está definida tras el if y length() es 5. Es la respuesta.","Por el flow scoping, s sí está en alcance tras el if.","El patrón coincide con el String, no hay cast fallido."],
["f(5) es int, f(50) es big, f(\"x\") es str, f(null) es null y f(2.0) es other. Es la respuesta.","f(50) cumple i > 10, así que es big y no int.","f(5) no cumple i > 10, así que no es big.","case null admite el null explícitamente, no se lanza NullPointerException."],
["No compila, así que no imprime nada; además int no sería el resultado para 50.","No compila, así que no imprime nada.","Integer i ya cubre todos los Integer, así que el caso con guard queda dominado y no compila. Es la respuesta.","Los guards se admiten con cualquier patrón de tipo; el problema es el orden."],
["No se llega a comparar con 'a': el selector es null.","No se llega a default: el selector null lanza la excepción antes.","Un switch sobre un String null sin case null lanza NullPointerException, que el catch imprime. Es la respuesta.","El catch imprime NPE, por lo que algo sí se imprime."],
["x12 sería concatenar sin sumar; los paréntesis suman 1 + 2 antes.","El patrón anidado coincide (s = x, a = 1, b = 2) y a + b = 3. Es la respuesta.","El patrón sí coincide con Pair(String, Pair(Integer, Integer)).","Los record patterns anidados están permitidos en Java 21."],
["Point(1,2) no cumple x == y, así que no es diag.","Point(3,3) es diag, Point(1,2) es point y \"p\" cae en default. Es la respuesta.","Point(3,3) cumple el guard x == y, así que es diag, no point.","\"p\" es un String, no un Point, por lo que cae en default."],
["La barra invertida une 'World' con '!', los 2 espacios relativos se conservan y el delimitador deja un salto final. Es la respuesta.","La barra invertida elimina el salto de línea antes de '!', así que '!' sigue en la misma línea que World.","La barra invertida elimina ese salto y los 2 espacios de sangría relativa de World se conservan.","El delimitador de cierre está en su propia línea, así que sí hay salto final."],
["4 sería contar solo 'a', 'b' y dos saltos, sin los espacios conservados.","6 olvida los 2 espacios que conserva cada línea.","El delimitador de cierre queda 2 espacios a la izquierda del contenido, así que cada línea conserva 2 espacios: '  a\\n  b\\n' son 8 caracteres. Es la respuesta.","10 supone más sangría residual de la que queda."],
["var necesita un inicializador del que inferir el tipo y null no tiene tipo: no compila. Es la respuesta.","var n = 10 infiere int.","Infiere ArrayList<String>.","El índice de un for puede declararse con var."],
["SUN da 0, pero MON tiene 3 letras y yield 3 * 2 da 6, no 3.","SUN = 0, MON = 3 * 2 = 6, FRIDAY = 6 * 2 = 12. Es la respuesta.","SUN coincide con el primer caso y devuelve 0, no 6.","FRIDAY tiene 6 letras, así que devuelve 12, no 10."],
["Se imprime 2, pero no hay break después, así que continúa.","Entra en case 2, sigue por case 3 y se detiene en su break: 23. Es la respuesta.","El break de case 3 impide ejecutar default.","La sintaxis clásica con dos puntos es válida."],
["add() no funciona sobre una lista no modificable, así que no se imprime la lista.","Stream.toList() devuelve una lista no modificable y add() lanza UnsupportedOperationException. Es la respuesta.","IllegalStateException no se usa para colecciones inmutables.","No hay iteración, así que no hay modificación concurrente."],
["List.of(\"a\", null) lanza NullPointerException, así que el primer valor es 2 pero el segundo no es ok.","Stream.toList() admite null (tamaño 2) y List.of lanza NPE. Es la respuesta.","El stream con null no lanza NPE; solo List.of lo hace.","El tamaño de la lista del stream es 2, no 1."],
["[1, 2, 3] sería sin mapMulti; aquí cada n se emite n veces.","Emite el 1 una vez, el 2 dos veces y el 3 tres veces. Es la respuesta.","No se emite 1,1,2,2,3,3: cada n se repite n veces, no dos.","No emite índices, sino el propio n."],
["ofNullable(null) está vacío y or() aporta 'b'; el segundo Optional se convierte en 'A', por lo que el resultado es bA. Es la respuesta.","El orden de concatenación es a + b, con a = \"b\" y b = \"A\".","Optional.of(\"a\") tiene valor, así que map lo convierte en 'A', no se usa el 'z'.","get() no falla porque or() aporta un valor."],
["Un hilo virtual siempre es daemon. Es la respuesta.","Los hilos virtuales los gestiona la JVM y se multiplexan sobre pocos hilos de plataforma.","No se agrupan en pools: se crea uno nuevo por tarea.","setDaemon(false) en un hilo virtual lanza IllegalArgumentException."],
["Falta 'task': close() del executor espera a que termine la tarea.","close() espera a la tarea, así que 'task' sale antes que 'done'. Es la respuesta.","'done' no se adelanta porque close() bloquea hasta que acaba la tarea.","Ambas líneas se imprimen."],
["addFirst(0) deja [0, 1, 2, 3]; reversed() es [3, 2, 1, 0], getFirst() 0 y getLast() 3. Es la respuesta.","reversed() devuelve la lista en orden inverso, no la original.","getFirst() es 0 y getLast() es 3, no al revés.","List tiene addFirst desde Java 21 (SequencedCollection)."],
["Sería una copia hecha antes del add; reversed() es una vista.","reversed() es una vista y refleja el 4 añadido después. Es la respuesta.","La vista está invertida, no en orden ascendente.","No se itera mientras se modifica, así que no hay ConcurrentModificationException."],
["putFirst coloca la entrada al principio, no al final.","putFirst inserta c al inicio: {c=3, a=1, b=2}. Es la respuesta.","c queda primero, no entre a y b.","LinkedHashMap tiene putFirst desde Java 21 (SequencedMap)."],
["strip deja 'hi' (2), repeat(3) da ababab y ' '.isBlank() es true. Es la respuesta.","strip elimina los espacios, así que length es 2, no 6; y ' ' es blank.","' ' solo tiene espacios, así que isBlank() es true.","repeat repite la cadena completa, no cada letra."],
["Eso sería split normal; splitWithDelimiters conserva los delimitadores.","Los delimitadores (1 y 22) se incluyen en el resultado: [a, 1, b, 22, c]. Es la respuesta.","\\d+ coincide con '22' completo, no con cada dígito por separado.","El resultado también incluye los fragmentos de texto, no solo los delimitadores."],
["b es una copia hecha antes de añadir 3, así que no ve el 3.","b conserva 2 elementos y a tiene 3. Es la respuesta.","a tiene 3 elementos tras el add y b sigue con 2.","Solo se modifica a, que es un ArrayList mutable; no se modifica la copia."],
["Map.of rechaza claves duplicadas, no conserva una.","Map.of no produce un mapa con la clave repetida.","Map.of lanza IllegalArgumentException por la clave duplicada. Es la respuesta.","No hay valores null aquí; el problema es la clave duplicada."],
["Cada palabra aparece más de una vez salvo c; los conteos son 3, 2 y 1.","a aparece 3 veces, b 2 y c 1, ordenados por clave. Es la respuesta.","TreeMap ordena por clave (a, b, c), no por valor.","Los conteos están invertidos."],
["counting() cuenta los elementos de cada grupo (b y d, aa y cc, eee). Es la respuesta.","Eso sería con toList() en lugar de counting().","TreeMap ordena las claves ascendentemente.","Hay dos elementos de longitud 1 y dos de longitud 2."],
["El formato es suma/cantidad, no cantidad/suma.","Suma = 10 y cantidad = 4, formateado como s/c: 10/4. Es la respuesta.","La suma (10) y la cantidad (4) son distintas.","La suma de 1 a 4 es 10, no 5."],
["Falta ' NPE': ConcurrentHashMap no admite valores null.","HashMap acepta null (r = ok) y ConcurrentHashMap lanza NPE (' NPE'). Es la respuesta.","El HashMap se ejecuta antes y no falla; el NPE se captura y se concatena.","El código compila sin problemas."],
["6 es solo el primer paso (2 * 3).","(2 * 3) + 4 = 10. Es la respuesta.","No se multiplica por 4.","thenCombine suma con Integer::sum: 6 + 4 = 10, no 14."],
["volatile garantiza visibilidad, pero count++ sigue sin ser atómico.","Un int sin sincronización pierde actualizaciones.","AtomicInteger.incrementAndGet es atómico y no usa bloqueos explícitos. Es la respuesta.","Integer es inmutable y count++ crea otro objeto; tampoco es atómico."],
["Los recursos se cierran en orden inverso al de declaración, no en el mismo.","Cuerpo, cierre de b, cierre de a, y luego catch y finally. Es la respuesta.","Los recursos se cierran antes de ejecutar el catch.","Los recursos se cierran antes del catch y del finally."],
["El valor de retorno se evalúa antes de finally y no cambia: devuelve 1. Es la respuesta.","El retorno ya se calculó antes de finally; modificar x después no lo afecta.","No hay ningún 3.","El código compila sin problemas."],
["No compila: las alternativas del multi-catch están emparentadas.","FileNotFoundException es subclase de IOException, así que el multi-catch no compila. Es la respuesta.","FileReader.close() sí declara IOException.","No compila, así que no llega a ejecutarse."],
["Solo 127 está en la caché de Integer.","127 está en la caché (mismo objeto, true) y 128 no (false). Es la respuesta.","127 comparte referencia con la caché, así que a == b es true.","128 no está en la caché; 127 sí."],
["get(0) lanzaría IndexOutOfBoundsException, pero getFirst() lanza otra excepción.","getFirst() lanza NoSuchElementException si no hay elementos. Es la respuesta.","No hay ninguna desreferencia nula.","EmptyStackException es propia de java.util.Stack."]
];
