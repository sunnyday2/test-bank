// Prueba "Java Senior": preguntas originales derivadas de un documento de estudio (con sus errores corregidos). Formato igual que data-softserve.js. Las preguntas con code se compilaron y ejecutaron con JDK (--release 21).
const SEN_Q = [
{q:"What problem do Flyway and Liquibase solve in a Java service backed by a relational database?",o:["They provide connection pooling between the service and the database.","They keep the schema under version control: ordered migration scripts are applied automatically and the applied ones are recorded in a history table.","They generate SQL at runtime from entity classes so the schema never has to be written by hand.","They replace database backups by storing a copy of the data in each migration."],c:[1],n:"Las herramientas de migración versionan el esquema como código y registran qué cambios ya se aplicaron en cada entorno."},
{q:"A migration file V3__add_index.sql was already applied in production. A developer edits the file and deploys. With default Flyway settings, what happens on the next migrate?",o:["Flyway silently re-runs V3 with the new content.","Flyway ignores the change without any message.","Validation fails because the checksum of the file no longer matches the one stored in the schema history table.","Flyway automatically reverts V3 and applies the edited version."],c:[2],n:"Nunca se edita una migración ya aplicada: se crea una nueva (por ejemplo V4)."},
{q:"You must rename the column fullname to name in a table used by a service running with zero downtime, where the old and new application versions run side by side during the deploy. Which approach is correct?",o:["Stop the database, rename the column manually, and restart all instances.","Expand/contract: add the new column, have the app write both and read the new one, backfill old rows, and drop the old column in a later release.","Drop the column and recreate it with the new name, then reload the data from a backup.","Run a single ALTER TABLE ... RENAME COLUMN migration just before deploying the new version."],c:[1],n:"Expand/contract (o migración en paralelo) divide un cambio incompatible en varios cambios compatibles hacia atrás."},
{q:"While the previous application version is still serving traffic, which schema change is the safest to apply?",o:["Renaming a table that the old version queries.","Dropping a column that the old version still reads.","Adding a NOT NULL column without a default value to a table the old version inserts into.","Adding a new nullable column."],c:[3],n:"Los cambios aditivos (columnas nulas, tablas nuevas, índices) son compatibles hacia atrás; los destructivos o los renombrados no."},
{q:"Why do many teams prefer rolling forward with a new corrective migration over running a down (undo) migration in production?",o:["Because undo scripts are always generated automatically and are therefore dangerous.","Because an undo script cannot restore data that the change already deleted or transformed, and a tested forward fix is safer.","Because SQL databases do not support reverting schema changes under any circumstance.","Because Flyway and Liquibase forbid rollbacks by specification."],c:[1],n:"En producción suele ser más seguro corregir hacia adelante, y diseñar los cambios para que sean compatibles hacia atrás."},
{q:"A migration must update 200 million rows of a busy table (a data backfill). Which approach best preserves data consistency and availability?",o:["Update in small batches with separate commits, using an idempotent condition so it can resume after a failure.","Copy the table to a spreadsheet, edit it, and import it again.","Disable all constraints on the table, update, and enable them again later.","One UPDATE statement in a single long transaction executed at application startup."],c:[0],n:"Los backfills grandes se hacen por lotes e idempotentes, a menudo fuera del arranque de la aplicación."},
{q:"What does the following program print?",code:String.raw`import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

public class Main {
    public static void main(String[] args) {
        Map<String, String> h = new HashMap<>();
        h.put(null, "v");
        h.put("k", null);
        System.out.println(h.size());
        try {
            new ConcurrentHashMap<String, String>().put("k", null);
        } catch (NullPointerException e) {
            System.out.println("NPE");
        }
    }
}`,o:["1 and then NPE","2 and then NPE","NPE twice","2 and no second line"],c:[1],n:"ConcurrentHashMap no permite claves ni valores null, porque null sería ambiguo en lecturas concurrentes. HashMap sí los permite."},
{q:"Which statement about the equals()/hashCode() contract is correct?",o:["Overriding only equals() is safe for objects used as HashMap keys.","If two objects have the same hash code, they must be equal.","hashCode() must return a different value for every object.","If a.equals(b) is true, a.hashCode() must equal b.hashCode()."],c:[3],n:"Si dos objetos son iguales según equals(), deben devolver el mismo hashCode(). Lo contrario no es obligatorio."},
{q:"What does the following program print?",code:String.raw`import java.util.*;

public class Main {
    static class K {
        final int id;
        K(int id) { this.id = id; }
        @Override public int hashCode() { return id; }
    }

    static class K2 {
        final int id;
        K2(int id) { this.id = id; }
        @Override public int hashCode() { return id; }
        @Override public boolean equals(Object o) {
            return o instanceof K2 k && k.id == id;
        }
    }

    public static void main(String[] args) {
        Set<K> s1 = new HashSet<>(List.of(new K(1), new K(1)));
        Set<K2> s2 = new HashSet<>();
        s2.add(new K2(1));
        s2.add(new K2(1));
        System.out.println(s1.size() + " " + s2.size());
    }
}`,o:["1 1","2 1","1 2","2 2"],c:[1],n:"Un HashSet usa hashCode() para elegir la cubeta y equals() para decidir si dos elementos son el mismo."},
{q:"What does the following program print?",code:String.raw`public class Main {
    public static void main(String[] args) {
        String s = "java";
        s.toUpperCase();
        StringBuilder sb = new StringBuilder("java");
        sb.append("21");
        System.out.println(s + " " + sb);
    }
}`,o:["JAVA JAVA21","JAVA java21","java java21","java java"],c:[2],n:"Los métodos de String devuelven un objeto nuevo; StringBuilder es mutable y append() cambia el propio objeto."},
{q:"The class below declares a private final Date field and no setters. What does the program print, and why?",code:String.raw`import java.util.Date;

public class Main {
    static final class Event {
        private final Date when;
        Event(Date when) { this.when = when; }
        Date getWhen() { return when; }
    }

    public static void main(String[] args) {
        Date d = new Date(0);
        Event e = new Event(d);
        d.setTime(1000);
        System.out.println(e.getWhen().getTime());
    }
}`,o:["1000, because the constructor stores the caller's mutable Date without a defensive copy.","It does not compile because Date is mutable.","0, because the class is final and cannot change.","It throws UnsupportedOperationException."],c:[0],n:"Una clase inmutable debe hacer copias defensivas de los objetos mutables que recibe y devuelve."},
{q:"Which method signature follows the PECS rule (Producer Extends, Consumer Super) for copying elements from src into dst?",o:["<T> void copy(List<? super T> src, List<? extends T> dst)","<T> void copy(List<? extends T> src, List<? super T> dst)","<T> void copy(List<?> src, List<?> dst)","<T> void copy(List<T> src, List<? extends T> dst)"],c:[1],n:"Producer Extends, Consumer Super: lee con ? extends T y escribe con ? super T."},
{q:"What happens when the following code is compiled?",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<? extends Number> nums = new ArrayList<Integer>();
        nums.add(1);
        System.out.println(nums.size());
    }
}`,o:["It compiles and prints 0.","Compilation error on nums.add(1): with List<? extends Number> you can read elements but cannot add them.","It compiles but throws ClassCastException at runtime.","Compilation error on the declaration: a wildcard cannot be used with ArrayList<Integer>."],c:[1],n:"Un tipo ? extends T es de solo lectura en la práctica; para escribir se usa ? super T."},
{q:"What happens when the following code is compiled?",code:String.raw`import java.io.IOException;

public class Main {
    static void read() throws IOException {
        throw new IOException("disk");
    }

    public static void main(String[] args) {
        read();
        System.out.println("done");
    }
}`,o:["It compiles with a warning only.","It compiles but throws IOException at runtime.","It compiles and prints done.","Compilation error: unreported exception IOException; it must be caught or declared to be thrown."],c:[3],n:"Las excepciones comprobadas deben tratarse con try/catch o declararse con throws."},
{q:"What does the following program print?",code:String.raw`import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        Stream<Integer> s = Stream.of(1, 2, 3).filter(n -> {
            System.out.println("f" + n);
            return n > 1;
        });
        System.out.println("built");
        System.out.println(s.toList());
    }
}`,o:["built and then [2, 3] with no f lines","built, f1, f2, f3, [2, 3] (each on its own line, the last as the list)","f1, f2, f3, built, [2, 3]","Only [2, 3]"],c:[1],n:"Las operaciones intermedias de un Stream se ejecutan solo cuando se invoca una operación terminal."},
{q:"What happens when the following code is compiled? (The document's example assigns the result of the chain to List<String>.)",code:String.raw`import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        List<String> nombres = List.of("Ana", "Pedro", "Luis");
        List<String> resultado = nombres.stream()
                .filter(n -> n.length() > 3)
                .map(String::toUpperCase)
                .collect(Collectors.toList())
                .forEach(System.out::println);
    }
}`,o:["It compiles but resultado is null.","It compiles; resultado contains the uppercase names.","It compiles and prints the names, but resultado holds a copy.","Compilation error: forEach returns void, which cannot be converted to List<String>."],c:[3],n:"Si se necesita la lista, se guarda el resultado de collect() y después se recorre en otra sentencia."},
{q:"What does the following program print?",code:String.raw`import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> a = Stream.of(1, 2, 3).collect(Collectors.toList());
        a.add(4);
        List<Integer> b = Stream.of(1, 2, 3).toList();
        try {
            b.add(4);
        } catch (UnsupportedOperationException e) {
            System.out.println("UOE");
        }
        System.out.println(a);
    }
}`,o:["It throws UnsupportedOperationException on a.add(4) and ends.","UOE and then [1, 2, 3]","UOE and then [1, 2, 3, 4]","[1, 2, 3, 4] only, with no exceptions"],c:[2],n:"Collectors.toList() no garantiza el tipo de lista, aunque suele ser un ArrayList; Stream.toList() garantiza que no se pueda modificar."},
{q:"What does the following program print?",code:String.raw`import java.util.*;

public class Main {
    static String getNombre() { return null; }

    public static void main(String[] args) {
        Optional<String> nombre = Optional.ofNullable(getNombre());
        System.out.println(nombre.map(String::toUpperCase).orElse("SIN NOMBRE"));
        try {
            Optional.of(getNombre());
        } catch (NullPointerException e) {
            System.out.println("NPE");
        }
    }
}`,o:["NPE twice","SIN NOMBRE, then NPE","SIN NOMBRE only","null, then NPE"],c:[1],n:"Optional.of exige un valor no nulo; Optional.ofNullable admite null y devuelve un Optional vacío."},
{q:"How many times is \"fallback called\" printed by the following program?",code:String.raw`import java.util.*;

public class Main {
    static String fallback() {
        System.out.println("fallback called");
        return "x";
    }

    public static void main(String[] args) {
        Optional<String> o = Optional.of("a");
        String r1 = o.orElse(fallback());
        String r2 = o.orElseGet(() -> fallback());
        System.out.println(r1 + r2);
    }
}`,o:["Once, from orElse(fallback()), because its argument is evaluated eagerly; orElseGet takes a Supplier that is never called.","Zero times, because the Optional has a value.","Once, from orElseGet, because it is evaluated eagerly.","Twice, once for orElse and once for orElseGet."],c:[0],n:"Usa orElseGet cuando calcular el valor por defecto es costoso o tiene efectos secundarios."},
{q:"In which situation is G1 the default garbage collector of the JVM?",o:["Only if -XX:+UseG1GC is set explicitly in every Java version.","In Java 8 and earlier, always.","From Java 9 onwards on a server-class machine (at least 2 processors and about 1.8 GB of memory), in any other case JVM ergonomics select Serial.","G1 is never a default; ZGC is the default since Java 11."],c:[2],n:"Parallel GC era el predeterminado hasta Java 8 y G1 lo es desde Java 9 en entornos de servidor. En contenedores con poca CPU o memoria la JVM puede elegir Serial."},
{q:"A production service fails with java.lang.OutOfMemoryError: Java heap space. Which is the best first step to find the cause?",o:["Raise -Xmx until the error disappears.","Switch to the Serial collector.","Call System.gc() periodically in the code.","Capture a heap dump (for example with -XX:+HeapDumpOnOutOfMemoryError) and analyze what retains memory with a tool such as Eclipse MAT."],c:[3],n:"Para fugas se combinan logs de GC, métricas de heap y heap dumps analizados con MAT o VisualVM."},
{q:"Two threads each execute counter++ 1000 times on a shared int field declared volatile. What can be said about the final value?",o:["It may be less than 2000, because volatile guarantees visibility but not atomicity of the read-modify-write.","It is always 0, because volatile fields cannot be modified by threads.","The code does not compile with volatile.","It is always exactly 2000, because volatile makes the operation atomic."],c:[0],n:"Es una condición de carrera: el resultado depende del orden de ejecución de los hilos."},
{q:"What does the following program print?",code:String.raw`import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    public static void main(String[] args) throws Exception {
        AtomicInteger counter = new AtomicInteger();
        Thread[] ts = new Thread[4];
        for (int i = 0; i < ts.length; i++) {
            ts[i] = new Thread(() -> {
                for (int j = 0; j < 1000; j++) counter.incrementAndGet();
            });
            ts[i].start();
        }
        for (Thread t : ts) t.join();
        System.out.println(counter.get());
    }
}`,o:["1000","It throws IllegalThreadStateException","4000","Any value between 0 and 4000"],c:[2],n:"AtomicInteger resuelve el contador compartido sin bloqueos explícitos."},
{q:"What does the following program print?",code:String.raw`import java.util.concurrent.*;

public class Main {
    public static void main(String[] args) throws Exception {
        ExecutorService pool = Executors.newFixedThreadPool(2);
        Future<Integer> f = pool.submit(() -> 6 * 7);
        System.out.println(f.get() + " " + f.isDone());
        pool.shutdown();
    }
}`,o:["42 false","42 true","null true","Compilation error, because Runnable cannot return a value."],c:[1],n:"Callable devuelve un valor y puede lanzar excepciones comprobadas; Runnable no."},
{q:"Thread 1 locks A and then B, while Thread 2 locks B and then A. They sometimes freeze forever. What is the standard fix?",o:["Mark the lock fields as volatile.","Make both threads acquire the locks in the same global order (always A, then B).","Call Thread.sleep() before acquiring each lock.","Increase the size of the thread pool."],c:[1],n:"Un deadlock exige espera circular; ordenar los bloqueos o usar tryLock con timeout la evita."},
{q:"What does ExecutorService.shutdown() do?",o:["It stops accepting new tasks and lets already submitted tasks finish.","It restarts the pool with new threads.","It immediately interrupts all running tasks and discards the queue.","It blocks the caller until all tasks complete."],c:[0],n:"shutdown() es ordenado; shutdownNow() intenta interrumpir las tareas en ejecución."},
{q:"What does the following program print?",code:String.raw`import java.util.concurrent.CompletableFuture;

public class Main {
    public static void main(String[] args) {
        int r = CompletableFuture.supplyAsync(() -> 2)
                .thenApply(x -> x * 3)
                .thenCompose(x -> CompletableFuture.supplyAsync(() -> x + 1))
                .join();
        System.out.println(r);
    }
}`,o:["6","It does not compile because thenCompose needs a Runnable.","7","3"],c:[2],n:"thenApply transforma el resultado; thenCompose encadena otra operación asíncrona sin anidar futuros."},
{q:"What is the main benefit of constructor injection over field injection in Spring?",o:["Dependencies can be final and are explicit, and the class can be tested by simply passing mocks to the constructor.","Field injection is faster at runtime, constructor injection is not.","It is the only way Spring can create beans.","It avoids the need for @Component on the class."],c:[0],n:"La inyección por constructor es la práctica recomendada en Spring."},
{q:"What is the specific extra behavior of @Repository compared with a plain @Component?",o:["It exposes the class as an HTTP endpoint.","It enables transaction management automatically.","It makes the bean prototype scoped.","It enables translation of persistence exceptions into Spring's DataAccessException hierarchy."],c:[3],n:"@Service no añade comportamiento extra respecto a @Component; indica la capa de negocio."},
{q:"An @Transactional service method saves an order and then throws a checked exception (class PaymentException extends Exception) that propagates out of the method. With default settings, what happens to the saved order?",o:["The result depends on the database vendor only.","The transaction rolls back, so the order is not saved.","The transaction commits, because by default rollback happens only for unchecked exceptions and errors.","Spring throws an IllegalStateException and the order is half saved."],c:[2],n:"La regla de rollback por defecto de Spring solo cubre RuntimeException y Error."},
{q:"A method of a Spring service calls another method of the same class that is annotated with @Transactional, using this.process(). In a regular proxy-based setup, what happens?",o:["A new transaction is always created with REQUIRES_NEW.","The transactional advice is not applied, because the call does not go through the Spring proxy.","Spring throws a BeanCreationException at startup.","The call is intercepted via AspectJ weaving, always."],c:[1],n:"Para que @Transactional funcione, la llamada debe entrar por el proxy, por ejemplo desde otro bean."},
{q:"Which annotation marks a method of a @RestControllerAdvice class as the handler for a specific exception type?",o:["@ResponseStatus on the class only","@ExceptionHandler","@Transactional","@PathVariable"],c:[1],n:"@ControllerAdvice centraliza el manejo de errores de todos los controladores."},
{q:"In a Spring Boot 3.x application with spring-boot-starter-actuator and no management.endpoints.* properties, which Actuator endpoints are exposed over HTTP by default?",o:["None, Actuator is disabled until you add the YAML file","All endpoints, including env and beans","Only health","health, info and metrics"],c:[2],n:"Spring Boot expone por HTTP solo health; el ejemplo con exposure.include existe justamente para publicar info y metrics."},
{q:"Which of the following is NOT part of the JPA specification (jakarta.persistence)?",o:["@Entity","@OneToMany","@ManyToOne","@Transactional (org.springframework.transaction.annotation)"],c:[3],n:"JPA define el mapeo; Spring aporta la gestión declarativa de transacciones; Hibernate suele ser la implementación de JPA."},
{q:"In a Spring Security configuration, why must anyRequest().authenticated() be declared after the more specific requestMatchers rules?",o:["Because Spring Security sorts the rules alphabetically.","Because hasRole requires a database query.","Because authenticated() disables the matchers declared after it.","Because rules are evaluated in order and the first matching rule wins, so a catch-all rule placed first would shadow the others."],c:[3],n:"Con hasRole(\"ADMIN\") Spring busca la autoridad ROLE_ADMIN."},
{q:"What does the following program print? (Two UnaryOperators are chained with andThen.)",code:String.raw`import java.util.function.*;

public class Main {
    public static void main(String[] args) {
        UnaryOperator<String> normalize = s -> s.trim().toLowerCase();
        UnaryOperator<String> sanitize = s -> s.replaceAll("[^a-z0-9]", "");
        Function<String, String> pipeline = normalize.andThen(sanitize);
        System.out.println(pipeline.apply("  Hello, World 2!  "));
    }
}`,o:["It does not compile because UnaryOperator has no andThen method.","HELLOWORLD2","hello, world 2!","helloworld2"],c:[3],n:"UnaryOperator<T> es una Function<T,T>, por lo que se puede componer con andThen y compose."},
{q:"What happens when the following code is compiled? (The study document declares a variable this way.)",code:String.raw`import java.util.function.UnaryOperator;

public class Main {
    public static void main(String[] args) {
        UnaryOperator<Integer> double = n -> n * 2;
        System.out.println(double.apply(4));
    }
}`,o:["It compiles but throws a ClassCastException.","Compilation error: double is a reserved keyword and cannot be used as a variable name.","Compilation error: UnaryOperator<Integer> needs UnaryOperator<int>.","It compiles and prints 8."],c:[1],n:"El tipo y la lambda son correctos; el único problema es usar una palabra reservada como identificador."},
{q:"A Parent class later adds a new abstract method. What is the effect on a Child that extends Parent and on a ComposeChild that only holds a Parent reference through its constructor?",o:["Only ComposeChild stops compiling.","Neither class is affected.","Both classes stop compiling.","Child stops compiling until it implements the new method, while ComposeChild is unaffected."],c:[3],n:"\"Prefer composition over inheritance\": la composición reduce el acoplamiento a cambios del tipo base."},
{q:"Which statement best describes the Dependency Inversion Principle (DIP)?",o:["Subclasses must be substitutable for their base classes.","Every class must have only one reason to change.","Classes must be open for modification but closed for extension.","High-level modules should not depend on low-level modules; both should depend on abstractions."],c:[3],n:"En el ejemplo, depender de EmotionalMaturity en lugar de una clase concreta evita el acoplamiento fuerte."},
{q:"What does the following program print?",code:String.raw`class Parent {
    String name = "parent";
    String getName() { return name; }
}

class Child extends Parent {
    String name = "child";
    @Override String getName() { return name; }
}

public class Main {
    public static void main(String[] args) {
        Parent p = new Child();
        System.out.println(p.name + " " + p.getName());
    }
}`,o:["child child","parent parent","child parent","parent child"],c:[3],n:"El polimorfismo aplica a los métodos de instancia, no a los campos (ocultación de campos)."},
{q:"What happens when the following code is compiled? (It mirrors the document's ToxicPartner, whose implementations have default visibility.)",code:String.raw`interface Toxicity {
    void lie();
}

public class Main implements Toxicity {
    @Override
    void lie() {
        System.out.println("I don't know what you are talking about.");
    }

    public static void main(String[] args) {
        new Main().lie();
    }
}`,o:["It compiles and prints the message.","Compilation error: lie() in Main cannot implement lie() in Toxicity; attempting to assign weaker access privileges (was public).","It compiles only if the class is also declared abstract.","It compiles with a warning about package-private access."],c:[1],n:"Al implementar una interfaz hay que declarar los métodos como public."},
{q:"What does the following Decorator example print?",code:String.raw`interface Employee {
    String getResponsibilities();
    double getSalary();
}

class BackendDeveloper implements Employee {
    public String getResponsibilities() { return "Build backend API"; }
    public double getSalary() { return 60000.0; }
}

abstract class ResponsibilityDecorator implements Employee {
    protected final Employee employee;
    ResponsibilityDecorator(Employee employee) { this.employee = employee; }
    public double getSalary() { return employee.getSalary(); }
}

class DevOps extends ResponsibilityDecorator {
    DevOps(Employee employee) { super(employee); }
    public String getResponsibilities() {
        return employee.getResponsibilities() + ", manage CI/CD";
    }
}

public class Main {
    public static void main(String[] args) {
        Employee e = new DevOps(new BackendDeveloper());
        System.out.println(e.getResponsibilities() + " | " + e.getSalary());
    }
}`,o:["Build backend API, manage CI/CD | 0.0","Build backend API | 60000.0","Build backend API, manage CI/CD | 120000.0","Build backend API, manage CI/CD | 60000.0"],c:[3],n:"Un decorador implementa la misma interfaz, envuelve un objeto de ese tipo y puede añadir comportamiento; aquí no lo hace con getSalary()."},
{q:"When is an abstract class a better choice than an interface?",o:["When you need multiple inheritance of types.","When all the methods are abstract and there is no shared state.","When subclasses share state (fields), constructors or concrete behavior that should not be repeated.","When you want to allow instantiation with new."],c:[2],n:"Si solo se declaran métodos abstractos, lo habitual es una interfaz."},
{q:"Which set contains only HTTP methods that are idempotent according to the HTTP specification?",o:["GET, PUT, DELETE","POST, PATCH, DELETE","POST, PUT, PATCH","GET, POST, PUT"],c:[0],n:"GET, PUT y DELETE son idempotentes (además de HEAD y OPTIONS). POST no lo es sin un mecanismo adicional."},
{q:"A client sends POST /payments and the connection times out, so it retries. Which mechanism prevents charging twice?",o:["The client sends the key in the request body, because headers are not allowed to carry it.","The client changes the method to GET.","The client sends a new random Idempotency-Key header on every retry.","The client generates one Idempotency-Key header per operation, reuses it on retries, and the server stores the key with the response."],c:[3],n:"La clave debe ser única por operación y reutilizada en los reintentos."},
{q:"Which HTTP status code is the most appropriate for a successful POST that creates a new resource?",o:["201 Created, typically with a Location header","204 No Content","202 Accepted","200 OK"],c:[0],n:"201 suele acompañarse de la cabecera Location con la URL del nuevo recurso."},
{q:"A request has a valid access token, but the user's role does not allow the action. Which status code is correct?",o:["400 Bad Request","401 Unauthorized","403 Forbidden","404 Not Found"],c:[2],n:"401 = no autenticado; 403 = autenticado pero sin permiso."},
{q:"A user registers with an email that already exists and the database has a unique constraint. Which status code best describes the conflict with the current state of the resource?",o:["302 Found","500 Internal Server Error","409 Conflict","200 OK"],c:[2],n:"Se debe capturar la violación de unicidad y traducirla a 409 con un cuerpo de error claro."},
{q:"With Spring Data pagination, which request returns the second page of 20 users (page indexes are 0-based)?",o:["page=0&size=40","page=20&size=1","page=1&size=20","page=2&size=20"],c:[2],n:"Page<T> incluye el contenido y metadatos como totalPages y totalElements."},
{q:"The payload of a signed JWT (JWS) is:",o:["Encrypted, so it is safe to put passwords in it.","Always limited to 10 bytes.","Base64URL-encoded and signed, so anyone holding the token can read the claims, which must not contain secrets.","Stored on the server only; the client receives a random ID."],c:[2],n:"JWT es un formato de token; OAuth2 es el marco de autorización que puede emitir tokens de ese tipo."},
{q:"In the OAuth2 authorization code flow, what does the client application exchange with the authorization server to obtain an access token?",o:["An authorization code received after the user logged in and gave consent","The resource server's database credentials","The user's password","A CSRF cookie"],c:[0],n:"El servidor de recursos luego valida el token de acceso para permitir la llamada."},
{q:"In a hexagonal (ports and adapters) architecture, how is a JPA repository implementation classified?",o:["As a controller.","As an outbound adapter that implements an outbound port defined by the domain.","As part of the domain core.","As an inbound adapter that exposes REST endpoints."],c:[1],n:"El núcleo del dominio depende solo de puertos; los frameworks y la base de datos son adaptadores."},
{q:"A small team with a new product and unclear domain boundaries must ship quickly. Which starting point matches the usual guidance?",o:["A single package with no module boundaries.","Microservices sharing one database schema.","A modular monolith, splitting into microservices later if independent scaling or teams require it.","Many microservices from day one, one per entity."],c:[2],n:"Los microservicios se justifican por varios equipos, dominios bien separados y escalado independiente."},
{q:"What is the role of a circuit breaker in the half-open state?",o:["It permanently disables the fallback method.","It counts failures while letting every call pass.","It blocks every call until the application restarts.","It lets a limited number of trial calls through to check whether the failing service has recovered."],c:[3],n:"Estados: closed (normal), open (falla rápido sin llamar al servicio) y half-open (pruebas controladas)."},
{q:"Which retry policy is the best practice when calling a remote service?",o:["Never set a timeout, to avoid cancelling slow calls.","Retry every request in parallel with no timeout.","Use a timeout and a limited number of retries with exponential backoff, only for idempotent or safely repeatable operations.","Retry immediately and without limit until it succeeds."],c:[2],n:"Retry y timeout se combinan con circuit breaker para evitar fallos en cascada."},
{q:"A service saves an order in its database and then publishes an OrderCreated event to Kafka. It can crash between the two steps. Which pattern avoids losing the event?",o:["Publishing the event first and saving the order afterwards.","Transactional outbox: write the event to an outbox table in the same DB transaction as the order, and publish it from there afterwards.","Using a longer HTTP timeout.","Increasing the Kafka retention time."],c:[1],n:"Es el problema de la escritura doble (dual write). Los consumidores deben ser idempotentes, porque el outbox ofrece entrega al menos una vez."},
{q:"In event-driven architecture, what is the key property of the producer?",o:["It must be in the same JVM as the consumers.","It publishes the event to a broker without knowing who consumes it.","It waits for every consumer to finish before continuing.","It must know every consumer and call each one directly."],c:[1],n:"Es la desacoplación entre productor y consumidores."},
{q:"In a bank transfer, debiting account A succeeds, crediting account B fails, and the debit is undone. Which ACID property guarantees this?",o:["Isolation","Consistency","Atomicity","Durability"],c:[2],n:"Atomicidad: todo o nada. Consistencia, aislamiento y durabilidad completan ACID."},
{q:"Which isolation level is the lowest of the four standard SQL levels that prevents dirty reads?",o:["SERIALIZABLE","READ UNCOMMITTED","REPEATABLE READ","READ COMMITTED"],c:[3],n:"De menor a mayor aislamiento: READ UNCOMMITTED, READ COMMITTED, REPEATABLE READ y SERIALIZABLE."},
{q:"A query loads 100 users, and then the code calls user.getPosts() on each one, where posts is a lazy @OneToMany association. How many SQL queries are executed?",o:["101","100","2","1"],c:[0],n:"Se resuelve con JOIN FETCH o @EntityGraph para traer lo necesario en una sola consulta."},
{q:"According to the JPA specification, what is the default fetch type of @ManyToOne and @OneToMany?",o:["@ManyToOne is LAZY and @OneToMany is EAGER.","@ManyToOne is EAGER and @OneToMany is LAZY.","Both are EAGER.","Both are LAZY."],c:[1],n:"Conviene declarar fetch = LAZY en @ManyToOne y cargar explícitamente lo necesario."},
{q:"What typically happens when a lazy association is accessed after the persistence session or transaction has been closed?",o:["The database is locked until the application restarts.","Hibernate silently returns an empty collection.","Hibernate throws LazyInitializationException.","The association is loaded EAGER automatically."],c:[2],n:"Se evita cargando lo necesario dentro de la transacción (JOIN FETCH, EntityGraph) o usando DTOs."},
{q:"Why use Testcontainers instead of an in-memory database such as H2 for repository integration tests?",o:["It runs the tests without Docker, using only the JVM.","It mocks the database with Mockito.","It starts disposable containers with the same database engine used in production, so SQL dialect and features are tested for real.","It removes the need for any integration tests."],c:[2],n:"Testcontainers es una librería Java que levanta contenedores desechables para las pruebas."},
{q:"Which sequence describes the TDD cycle?",o:["Write the code, write a test, deploy.","Write all the code, then write tests for the code.","Refactor, write the code, write the test.","Write a failing test (red), write the minimum code to pass (green), refactor."],c:[3],n:"TDD: test que falla, código mínimo que lo pasa, refactor sin romperlo."},
{q:"Which kind of test is the most appropriate to verify that a custom JPQL query returns the correct rows?",o:["A test with Thread.sleep().","An integration test against a real database engine.","A unit test with a mocked repository.","A unit test of a pure calculation method."],c:[1],n:"Unitarios: lógica de negocio aislada. Integración: persistencia, consultas, colas y servicios externos."},
{q:"What does the following program print? (findDuplicates from InterviewProblems, with the input {7, 7, 7, 7}.)",code:String.raw`import java.util.*;

public class Main {
    static List<Integer> findDuplicates(int[] nums) {
        Set<Integer> seen = new HashSet<>();
        Set<Integer> duplicates = new HashSet<>();
        for (int n : nums) {
            if (!seen.add(n)) {
                duplicates.add(n);
            }
        }
        return new ArrayList<>(duplicates);
    }

    public static void main(String[] args) {
        List<Integer> r = findDuplicates(new int[]{7, 7, 7, 7});
        System.out.println(r + " " + r.size());
    }
}`,o:["[7] 1","[7, 7, 7] 3","[7, 7] 2","[] 0"],c:[0],n:"En el ejemplo original, el orden de los duplicados depende del HashSet y no está garantizado."},
{q:"What does the following program print? (isValidParentheses from InterviewProblems, adapted to ArrayDeque.)",code:String.raw`import java.util.*;

public class Main {
    static boolean isValid(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        Map<Character, Character> pairs = Map.of(')', '(', ']', '[', '}', '{');
        for (char ch : s.toCharArray()) {
            if (ch == '(' || ch == '[' || ch == '{') {
                stack.push(ch);
            } else if (pairs.containsKey(ch)) {
                if (stack.isEmpty() || stack.pop() != pairs.get(ch)) {
                    return false;
                }
            }
        }
        return stack.isEmpty();
    }

    public static void main(String[] args) {
        System.out.println(isValid("([)]") + " " + isValid("{[]}") + " " + isValid("(("));
    }
}`,o:["true true true","true false false","false true false","false true true"],c:[2],n:"La comparación pop() != pairs.get(ch) compara referencias de Character; funciona porque los valores ASCII están en la caché de Character, aunque equals() sería más seguro."},
{q:"The program below builds a List<int[]>, like the one mergeIntervals returns in the document. What does it print?",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        List<int[]> result = new ArrayList<>();
        result.add(new int[]{1, 6});
        System.out.println(result.toString().startsWith("[[I@"));
        System.out.println(Arrays.toString(result.get(0)));
    }
}`,o:["true and then [I@6d06d69c","false and then [1, 6]","Compilation error, because List<int[]> is not allowed.","true and then [1, 6]"],c:[3],n:"Por eso el main del documento no muestra los intervalos de forma legible: imprime referencias a arrays."},
{q:"What does the following program print? (mergeIntervals with unsorted input.)",code:String.raw`import java.util.*;

public class Main {
    static List<int[]> mergeIntervals(int[][] intervals) {
        List<int[]> result = new ArrayList<>();
        Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
        int[] current = intervals[0];
        for (int i = 1; i < intervals.length; i++) {
            if (intervals[i][0] <= current[1]) {
                current[1] = Math.max(current[1], intervals[i][1]);
            } else {
                result.add(current);
                current = intervals[i];
            }
        }
        result.add(current);
        return result;
    }

    public static void main(String[] args) {
        int[][] in = {{8, 10}, {1, 3}, {2, 6}};
        List<int[]> merged = mergeIntervals(in);
        System.out.println(Arrays.deepToString(merged.toArray()));
        System.out.println(in[0][1]);
    }
}`,o:["[[1, 10]] and then 10","[[1, 6], [8, 10]] and then 6","[[1, 6], [8, 10]] and then 3","[[1, 3], [2, 6], [8, 10]] and then 3"],c:[1],n:"Efecto secundario: Arrays.sort ordena la entrada in situ y current referencia un array de la entrada, que se modifica."},
{q:"What does the following program print? (groupAnagrams logic from InterviewProblems; the group order is not shown on purpose.)",code:String.raw`import java.util.*;

public class Main {
    public static void main(String[] args) {
        String[] strs = {"eat", "tea", "tan", "ate", "nat", "bat"};
        Map<String, List<String>> map = new HashMap<>();
        for (String word : strs) {
            char[] chars = word.toCharArray();
            Arrays.sort(chars);
            map.computeIfAbsent(new String(chars), k -> new ArrayList<>()).add(word);
        }
        List<Integer> sizes = new ArrayList<>();
        for (List<String> g : map.values()) sizes.add(g.size());
        Collections.sort(sizes);
        System.out.println(map.size() + " " + sizes + " " + map.containsKey("aet"));
    }
}`,o:["3 [1, 2, 3] true","6 [1, 1, 1, 1, 1, 1] false","2 [3, 3] true","3 [3, 2, 1] true"],c:[0],n:"El orden de los grupos y de las claves en un HashMap no está garantizado; por eso se imprimen tamaños ordenados."},
{q:"What does the following program print? (firstNonRepeatedCharacter from InterviewProblems.)",code:String.raw`import java.util.*;

public class Main {
    static Character firstNonRepeated(String s) {
        Map<Character, Integer> count = new LinkedHashMap<>();
        for (char ch : s.toCharArray()) {
            count.put(ch, count.getOrDefault(ch, 0) + 1);
        }
        for (Map.Entry<Character, Integer> e : count.entrySet()) {
            if (e.getValue() == 1) return e.getKey();
        }
        return null;
    }

    public static void main(String[] args) {
        System.out.println(firstNonRepeated("swiss") + " " + firstNonRepeated("aabb"));
    }
}`,o:["w null","i null","s null","w and then NullPointerException"],c:[0],n:"LinkedHashMap conserva el orden de inserción, lo que permite devolver el primer carácter único."},
{q:"What does the following program print? (BFS and DFS from InterviewProblems on a small graph.)",code:String.raw`import java.util.*;

public class Main {
    static Map<String, List<String>> g = new HashMap<>();

    static List<String> bfs(String start) {
        List<String> order = new ArrayList<>();
        Queue<String> queue = new LinkedList<>();
        Set<String> visited = new HashSet<>();
        queue.offer(start);
        visited.add(start);
        while (!queue.isEmpty()) {
            String node = queue.poll();
            order.add(node);
            for (String nb : g.getOrDefault(node, List.of())) {
                if (visited.add(nb)) queue.offer(nb);
            }
        }
        return order;
    }

    static void dfs(String node, Set<String> visited, List<String> order) {
        visited.add(node);
        order.add(node);
        for (String nb : g.getOrDefault(node, List.of())) {
            if (!visited.contains(nb)) dfs(nb, visited, order);
        }
    }

    public static void main(String[] args) {
        g.put("A", List.of("B", "C"));
        g.put("B", List.of("D"));
        g.put("C", List.of("D"));
        List<String> d = new ArrayList<>();
        dfs("A", new HashSet<>(), d);
        System.out.println(bfs("A") + " " + d);
    }
}`,o:["[A, B, C, D] [A, B, D, C]","[A, B, C, D] [A, B, C, D]","[A, B, D, C] [A, B, D, C]","[A, B, D, C] [A, B, C, D]"],c:[0],n:"BFS usa una cola y DFS usa recursión o una pila."},
{q:"What does the following LRU cache program print? (LinkedHashMap with accessOrder=true and removeEldestEntry, capacity 2.)",code:String.raw`import java.util.*;

public class Main {
    static class LRUCache extends LinkedHashMap<Integer, Integer> {
        private final int capacity;

        LRUCache(int capacity) {
            super(capacity, 0.75f, true);
            this.capacity = capacity;
        }

        @Override
        protected boolean removeEldestEntry(Map.Entry<Integer, Integer> eldest) {
            return size() > capacity;
        }
    }

    public static void main(String[] args) {
        LRUCache c = new LRUCache(2);
        c.put(1, 1);
        c.put(2, 2);
        c.get(1);
        c.put(3, 3);
        System.out.println(c.getOrDefault(2, -1) + " " + c.keySet());
    }
}`,o:["2 [2, 3]","-1 [2, 3]","-1 [1, 3]","-1 [3, 1]"],c:[2],n:"Con accessOrder=true cada get() mueve la entrada al final; removeEldestEntry elimina la primera cuando se supera la capacidad."},
{q:"What does the following program print? (reverseList from InterviewProblems.)",code:String.raw`public class Main {
    static class ListNode {
        int val;
        ListNode next;
        ListNode(int val) { this.val = val; }
    }

    static ListNode reverseList(ListNode head) {
        ListNode prev = null;
        ListNode curr = head;
        while (curr != null) {
            ListNode next = curr.next;
            curr.next = prev;
            prev = curr;
            curr = next;
        }
        return prev;
    }

    public static void main(String[] args) {
        ListNode a = new ListNode(1);
        a.next = new ListNode(2);
        a.next.next = new ListNode(3);
        ListNode r = reverseList(a);
        System.out.println(r.val + " " + r.next.val + " " + r.next.next.val + " " + a.next);
    }
}`,o:["3 2 1 2","3 2 1 and then NullPointerException","3 2 1 null","1 2 3 null"],c:[2],n:"Se mantienen tres punteros (prev, curr, next) y se invierte cada enlace en un solo recorrido."}
];
const SEN_E = [
["El pool de conexiones lo da una librería como HikariCP, no una herramienta de migraciones.","Cada migración tiene una versión, se aplica una sola vez en orden y queda registrada en una tabla de historial (flyway_schema_history o DATABASECHANGELOG). Es la respuesta.","Eso lo hace un ORM como Hibernate con su propiedad hbm2ddl; Flyway y Liquibase no generan el SQL a partir de entidades.","Las migraciones describen cambios de esquema o de datos, no sustituyen a los backups."],
["Una migración versionada se aplica una sola vez; Flyway no la vuelve a ejecutar.","Flyway compara el checksum guardado y detecta la diferencia, no la ignora.","Con validateOnMigrate activo (valor por defecto), Flyway detecta que el checksum cambió y aborta con un error. La corrección va en una migración nueva. Es la respuesta.","Flyway no revierte migraciones por su cuenta."],
["Eso implica tiempo de inactividad, justo lo que se quiere evitar.","Cada paso es compatible con la versión anterior y la siguiente de la aplicación. La columna vieja se elimina solo cuando nadie la usa. Es la respuesta.","Se pierden datos y hay una ventana de fallo; no es una migración sin corte.","Mientras la versión antigua siga activa, su SQL sigue usando fullname y empezará a fallar en cuanto se renombre."],
["Las consultas de la versión anterior apuntan al nombre antiguo y fallarían.","La versión anterior fallaría al consultar esa columna.","Los INSERT de la versión anterior no incluyen esa columna y fallarían (o la migración fallaría si hay filas).","La versión anterior ignora la columna nueva y sus INSERT siguen siendo válidos. Es la respuesta."],
["No es cierto: normalmente se escriben a mano, y ese no es el motivo del enfoque roll-forward.","Un DROP COLUMN o una transformación de datos no se deshace con un script: los datos originales ya no están. Es la respuesta.","Muchas bases de datos soportan DDL transaccional o permiten revertir cambios; el motivo es otro.","Liquibase tiene rollback; la preferencia por roll-forward es una práctica, no una prohibición."],
["Los lotes cortos reducen bloqueos y permiten reanudar sin repetir trabajo. Es la respuesta.","No es reproducible, no es atómico y pierde cambios concurrentes.","Deshabilitar restricciones permite datos inválidos mientras la aplicación sigue escribiendo.","Mantiene bloqueos y un log de transacción enorme, y bloquea el arranque de la aplicación."],
["HashMap guarda las dos entradas (la clave null y el valor null), así que el tamaño es 2.","HashMap permite una clave null y valores null, así que su tamaño es 2; ConcurrentHashMap lanza NullPointerException con valores null. Es la respuesta.","HashMap acepta claves y valores null; solo ConcurrentHashMap los rechaza.","ConcurrentHashMap no admite valores null: put lanza NullPointerException."],
["Sin hashCode() coherente, objetos iguales pueden caer en cubetas distintas y la búsqueda falla.","Dos objetos distintos pueden compartir hash code (colisión).","No hace falta que sea único; las colisiones están permitidas.","Es la regla del contrato: objetos iguales deben producir el mismo hash code. Es la respuesta."],
["K no sobrescribe equals(), así que dos instancias distintas no son iguales aunque coincida el hash.","K usa equals() por identidad (dos elementos distintos) y K2 compara por id (un solo elemento). Es la respuesta.","Está invertido: K tiene 2 elementos y K2 tiene 1.","K2 sí sobrescribe equals(), así que sus dos instancias se consideran el mismo elemento."],
["Ni s se modifica ni sb se convierte a mayúsculas.","toUpperCase() devuelve un String nuevo; el original no cambia.","String es inmutable, así que s sigue valiendo \"java\", mientras que StringBuilder se modifica en el mismo objeto. Es la respuesta.","append() sí modifica el StringBuilder."],
["La referencia a Date se comparte, así que setTime() desde fuera cambia el estado interno. Falta una copia defensiva (new Date(when.getTime())). Es la respuesta.","Compila sin problemas; el problema es de diseño, no de sintaxis.","La clase es final, pero el Date que contiene es mutable y se comparte con el exterior.","Date no lanza esa excepción; simplemente cambia."],
["Está invertido: src produce elementos (extends) y dst los consume (super).","src produce valores que se leen (? extends T) y dst los consume al escribir (? super T). Es la respuesta.","Con List<?> no se puede añadir nada salvo null, y no se conoce el tipo leído.","dst consume elementos, así que debe ser ? super T para poder añadirlos."],
["El compilador rechaza la llamada a add().","El compilador no sabe cuál es el subtipo concreto de la lista, así que no permite añadir elementos (salvo null). Es la respuesta.","El error se detecta en compilación, no en ejecución.","La declaración es válida; el error está en add()."],
["Es un error de compilación, no una advertencia.","El compilador ya rechaza el código.","read() siempre lanza la excepción, y además el compilador exige tratarla.","IOException es una excepción comprobada (checked) y main no la captura ni la declara con throws. Es la respuesta."],
["toList() es terminal y fuerza la evaluación, así que sí se imprimen las líneas f1, f2 y f3.","Las operaciones intermedias son perezosas: nada se ejecuta hasta la operación terminal toList(). Es la respuesta.","El filtro es una operación intermedia: no se ejecuta al construir el stream.","Se imprime también \"built\" y el rastro del filtro."],
["No compila; no llega a asignarse nada.","forEach() devuelve void, así que no hay lista que asignar.","No compila, y forEach no devuelve ninguna copia.","collect() devuelve la lista, pero forEach(...) es la última llamada de la cadena y devuelve void. Es la respuesta."],
["La excepción ocurre en b.add(4), no en a.add(4).","La primera lista sí admite add(4) y contiene cuatro elementos.","Stream.toList() (Java 16+) devuelve una lista no modificable y add() lanza UnsupportedOperationException; collect(Collectors.toList()) en la práctica devuelve una lista modificable. Es la respuesta.","toList() devuelve una lista no modificable; add() lanza la excepción."],
["ofNullable acepta null sin lanzar nada.","ofNullable(null) crea un Optional vacío (orElse da el valor por defecto) y of(null) lanza NullPointerException. Es la respuesta.","Optional.of(null) lanza NullPointerException, que el catch imprime como NPE.","map() sobre un Optional vacío no ejecuta la función y orElse devuelve \"SIN NOMBRE\"."],
["El argumento de orElse se evalúa antes de la llamada. orElseGet recibe un Supplier que no se invoca porque hay valor. Es la respuesta.","orElse() evalúa su argumento siempre, aunque el Optional tenga valor.","Es al revés: orElseGet es perezoso y orElse es el que evalúa siempre.","orElseGet() solo ejecuta el Supplier cuando el Optional está vacío."],
["Desde Java 9 es el predeterminado en máquinas server-class sin necesidad de bandera.","Java 8 usa Parallel GC por defecto.","G1 es el valor por defecto desde Java 9 en máquinas \"server-class\"; en equipos más pequeños la JVM elige Serial. Es la respuesta.","ZGC no es el predeterminado en ninguna versión LTS."],
["Puede retrasar el fallo pero no corrige una fuga de memoria.","El tipo de recolector no resuelve objetos que siguen referenciados.","Si los objetos siguen referenciados, el recolector no puede liberarlos.","Un heap dump muestra qué objetos se retienen y quién los referencia (dominators). Es la respuesta."],
["Dos hilos pueden leer el mismo valor y escribir el mismo resultado, perdiendo incrementos. Se usa AtomicInteger o synchronized. Es la respuesta.","volatile no impide modificaciones.","Un campo int volatile con ++ compila sin problema.","volatile garantiza visibilidad, no atomicidad; counter++ son tres pasos (leer, sumar, escribir)."],
["Son cuatro hilos con 1000 incrementos cada uno.","Cada hilo se inicia una sola vez, así que no hay excepción.","Cada incrementAndGet es atómico y join() espera a que terminen los cuatro hilos. Es la respuesta.","Con AtomicInteger no se pierden incrementos."],
["get() bloquea hasta que la tarea termina, por lo que isDone() ya es true.","submit(Callable) devuelve un Future; get() espera el resultado (42) y después isDone() es true. Es la respuesta.","Con Callable el Future devuelve el resultado de la tarea, no null.","El lambda devuelve un valor, así que submit lo trata como Callable<Integer>."],
["volatile no afecta a la exclusión mutua ni al orden de adquisición.","Si todos los hilos adquieren los bloqueos en el mismo orden, no puede formarse la espera circular. Es la respuesta.","Reduce la probabilidad pero no elimina el interbloqueo.","Más hilos no rompen la espera circular y pueden empeorarla."],
["shutdown() inicia un cierre ordenado: las tareas ya enviadas se completan y las nuevas se rechazan. Es la respuesta.","No reinicia nada.","Eso lo hace shutdownNow().","Esa espera se hace con awaitTermination(); shutdown() no bloquea."],
["thenCompose todavía suma 1 al resultado anterior.","thenCompose recibe una función que devuelve otro CompletionStage; el código compila.","supplyAsync(2) -> thenApply(x*3) = 6 -> thenCompose(x+1 en otra tarea) = 7. Es la respuesta.","El primer paso da 2 y thenApply lo multiplica por 3."],
["Los campos final garantizan inmutabilidad y el constructor muestra qué necesita la clase; no hace falta Spring ni reflexión para probarla. Es la respuesta.","El rendimiento en ejecución no es el motivo.","Spring también soporta inyección por campos y setters.","La anotación sigue siendo necesaria para registrar el bean."],
["Eso lo hace @RestController o @Controller.","Las transacciones requieren @Transactional (y @EnableTransactionManagement, que Spring Boot activa).","El ámbito por defecto sigue siendo singleton.","Un post-processor traduce las excepciones propias de la tecnología de persistencia a DataAccessException. Es la respuesta."],
["La regla la define Spring, no el proveedor de la base de datos.","Por defecto Spring solo hace rollback con RuntimeException y Error.","Las excepciones comprobadas no provocan rollback por defecto; se usa @Transactional(rollbackFor = PaymentException.class) para cambiarlo. Es la respuesta.","Spring no lanza esa excepción en este caso."],
["La propagación no cambia, ya que ni siquiera se intercepta la llamada.","La transacción se aplica mediante un proxy; las llamadas internas (self-invocation) lo saltan. Es la respuesta.","No hay ningún error de arranque.","Eso solo ocurre con el modo AspectJ, que no es el predeterminado."],
["@ResponseStatus fija el código HTTP, pero no asocia el método a una excepción.","Se aplica al método y recibe la clase de excepción que se maneja. Es la respuesta.","Controla transacciones, no el manejo de errores web.","Enlaza una variable de la URL, no maneja excepciones."],
["health está disponible por defecto.","Eso era el comportamiento de Spring Boot 1.x; hoy sería un riesgo de seguridad.","En Spring Boot reciente solo el endpoint health se expone por HTTP sin configuración adicional. Es la respuesta.","Por defecto, solo health está expuesto por HTTP; para los demás hay que usar management.endpoints.web.exposure.include."],
["Es una anotación de JPA.","Es una anotación de JPA.","Es una anotación de JPA.","Pertenece a Spring Framework, no a JPA ni a Hibernate. Es la respuesta."],
["No se ordenan alfabéticamente.","No tiene relación con consultas a base de datos.","No las deshabilita, pero la regla general captura la solicitud antes de llegar a ellas.","El orden determina el resultado: las reglas específicas deben ir antes de la general. Es la respuesta."],
["UnaryOperator extiende Function, así que hereda andThen().","normalize convierte a minúsculas, no a mayúsculas.","sanitize se aplica después y elimina la coma, los espacios y el signo de exclamación.","normalize deja \"hello, world 2!\" y sanitize elimina todo lo que no sea a-z ni 0-9. Es la respuesta."],
["El error ocurre antes, en compilación.","double es una palabra reservada de Java (tipo primitivo). Hay que usar otro nombre, por ejemplo doubleIt. Es la respuesta.","Los genéricos no admiten primitivos y UnaryOperator<Integer> es válido.","No compila por el nombre de la variable."],
["Es al revés.","Una subclase concreta debe implementar todos los métodos abstractos heredados.","La clase que usa composición no hereda nada.","La herencia acopla la subclase a los cambios del padre; la composición solo depende de la API que usa. Es la respuesta."],
["Es el principio de sustitución de Liskov (LSP).","Es el principio de responsabilidad única (SRP).","Es una versión invertida del principio abierto/cerrado.","Se programa contra interfaces, y las implementaciones concretas se inyectan. Es la respuesta."],
["Los campos no se sobrescriben: p.name usa el tipo declarado (Parent).","getName() es un método de instancia y se resuelve por el tipo real (Child).","Está invertido.","Los campos se resuelven por el tipo declarado de la referencia (Parent) y los métodos por el tipo real del objeto (Child). Es la respuesta."],
["No compila por la visibilidad del método.","Los métodos de una interfaz son public implícitamente, y la implementación no puede reducir la visibilidad. Es la respuesta.","Declarar la clase abstracta no cambia la regla de visibilidad.","Es un error, no una advertencia."],
["El salario se delega al objeto envuelto y vale 60000.0.","DevOps agrega \", manage CI/CD\" a la cadena.","Nada suma salarios; el decorador solo delega.","El decorador agrega texto a las responsabilidades, pero getSalary() solo delega en el objeto envuelto, por lo que el salario no cambia. Es la respuesta."],
["Una clase puede implementar varias interfaces, pero extender solo una clase.","En ese caso una interfaz es suficiente (y más flexible).","Una clase abstracta puede tener campos, constructores y métodos concretos con lógica común. Es la respuesta.","Ni las clases abstractas ni las interfaces se pueden instanciar directamente."],
["Repetir una de estas peticiones produce el mismo efecto en el servidor. Es la respuesta.","POST y PATCH no son idempotentes por definición.","POST y PATCH no son idempotentes por definición.","POST normalmente crea recursos y no es idempotente."],
["La clave se envía en una cabecera HTTP (Idempotency-Key).","GET no debe crear cobros.","Con una clave distinta el servidor no puede reconocer el reintento.","El servidor reconoce la clave repetida y devuelve la respuesta anterior en lugar de procesar otro cobro. Es la respuesta."],
["Indica que se creó un recurso nuevo. Es la respuesta.","Indica éxito sin cuerpo y no señala una creación.","Indica que el procesamiento aún no ha terminado.","Es válido en general, pero 201 es el código específico de creación."],
["La petición está bien formada; el problema son los permisos.","401 se usa cuando falta autenticación o la credencial no es válida.","La identidad es conocida, pero no tiene permiso. Es la respuesta.","El recurso existe; el problema es la autorización."],
["Es una redirección y no tiene sentido aquí.","Es un error previsible del cliente, no un fallo inesperado del servidor.","Indica un conflicto con el estado actual del recurso. Es la respuesta.","La operación no tuvo éxito."],
["Devuelve los 40 primeros elementos en una sola página.","Eso pide el elemento número 21 como página de tamaño 1.","page=1 es la segunda página; los elementos 20 a 39. Es la respuesta.","Con índices que empiezan en 0, page=2 es la tercera página."],
["La firma garantiza integridad, no confidencialidad.","No existe ese límite.","Solo se codifica y firma: cualquiera que tenga el token puede decodificar su contenido. Es la respuesta.","Eso describe una sesión opaca, no un JWT."],
["El código se canjea (en el servidor de autorización) por un token de acceso. Es la respuesta.","No tienen relación con el flujo.","El flujo existe para evitar que la aplicación cliente maneje la contraseña del usuario.","Es un mecanismo distinto."],
["Un controlador es un adaptador de entrada.","El dominio define el puerto (interfaz) y la persistencia JPA lo implementa desde fuera. Es la respuesta.","El dominio no debe depender de JPA ni de ningún framework.","Un adaptador de entrada recibe solicitudes (HTTP, batch, etc.); JPA es persistencia."],
["Dificulta separar el sistema después.","Pierde las ventajas de la autonomía y mantiene el acoplamiento de datos.","Es simple de desplegar y probar, y los módulos (users, orders, payments) permiten separar más adelante. Es la respuesta.","Añade complejidad operativa y de red cuando todavía no se conocen las fronteras del dominio."],
["El fallback se usa cuando el circuito está abierto o hay un fallo.","Eso es el estado cerrado (closed).","Ese comportamiento corresponde al estado abierto con un tiempo fijo, no al semiabierto.","Si las pruebas tienen éxito, el circuito vuelve a closed; si fallan, vuelve a open. Es la respuesta."],
["Un timeout protege los recursos del cliente.","Sin timeout los hilos quedan bloqueados y la carga se multiplica.","Limita la carga extra y evita duplicar efectos. Es la respuesta.","Puede saturar aún más un servicio que ya está fallando."],
["Solo cambia el problema de sitio: el evento puede publicarse sin que se guarde el pedido.","El evento y el pedido se confirman atómicamente y un proceso aparte lo publica (con entrega al menos una vez). Es la respuesta.","No hay relación con la atomicidad entre la base de datos y el broker.","No ayuda si el evento nunca llegó a publicarse."],
["Con Kafka o RabbitMQ pueden estar en procesos distintos.","El broker distribuye el evento y se pueden añadir consumidores sin modificar al productor. Es la respuesta.","Normalmente es asíncrono.","Eso sería acoplamiento directo, lo contrario a este estilo."],
["Controla la interferencia entre transacciones concurrentes.","Garantiza que se pasa de un estado válido a otro válido; lo que revierte el débito es la atomicidad.","O se ejecuta toda la transacción o ninguna parte. Es la respuesta.","Garantiza que lo confirmado persista tras un fallo."],
["Evita lecturas sucias, pero no es el más bajo que lo hace.","Permite leer cambios no confirmados.","Evita lecturas sucias, pero no es el más bajo que lo hace.","Solo se leen datos confirmados. Es el primer nivel que evita lecturas sucias. Es la respuesta."],
["Una consulta para los usuarios y una por cada colección de posts: es el problema N+1. Es la respuesta.","Faltaría la consulta inicial que carga los usuarios.","La colección se carga una vez por cada usuario, no una sola vez.","Eso ocurriría con JOIN FETCH, no con carga perezosa."],
["Está invertido.","Las asociaciones a un solo valor son EAGER por defecto y las colecciones son LAZY. Es la respuesta.","@OneToMany es LAZY por defecto.","@ManyToOne es EAGER por defecto."],
["No hay ningún bloqueo de ese tipo.","No devuelve una colección vacía de forma silenciosa.","El proxy no puede cargar los datos sin una sesión abierta. Es la respuesta.","La carga no cambia automáticamente de tipo."],
["Testcontainers necesita un entorno de contenedores, normalmente Docker.","No simula la base de datos; levanta una real.","Se obtiene infraestructura real, aislada y reproducible. Es la respuesta.","Sirve precisamente para escribirlas."],
["Eso no es TDD.","Eso es tests después, no TDD.","El test se escribe antes que el código.","Es el ciclo red-green-refactor. Es la respuesta."],
["No valida la consulta.","Hay que ejecutar la consulta contra una base de datos real (por ejemplo con Testcontainers). Es la respuesta.","Con un mock no se ejecuta la consulta real.","No toca la persistencia."],
["seen.add devuelve false para el 7 repetido y duplicates (un Set) lo guarda una sola vez. Es la respuesta.","Los duplicados se guardan en un Set, así que cada valor aparece una vez.","El Set elimina los repetidos.","El 7 se repite, así que sí es un duplicado."],
["([)] no es válido porque el cierre ) no coincide con el último abierto (; \"((\" deja la pila no vacía.","{[]} sí está bien balanceado.","([)] cierra ) cuando el tope es [; {[]} es válido; \"((\" deja la pila con elementos. Es la respuesta.","\"((\" termina con la pila no vacía y devuelve false."],
["Arrays.toString formatea el contenido del array y escribe [1, 6].","List.toString() usa toString() de cada elemento, y un int[] imprime tipo y hash (\"[I@...\"), por lo que la primera línea es true.","List<int[]> es válido: los arrays son tipos de referencia.","Imprimir la lista directamente muestra referencias como [[I@6d06d69c]; para ver el contenido hay que usar Arrays.toString o Arrays.deepToString. Es la respuesta."],
["{8,10} no se solapa con {1,6}.","El método ordena la entrada y actualiza current[1] sobre el mismo array, que es in[0]; por eso la entrada también cambia. Es la respuesta.","El método fusiona dentro del mismo array {1,3}, así que el original queda modificado.","Los intervalos {1,3} y {2,6} se solapan y se fusionan."],
["Tres grupos de tamaños 3 (eat, tea, ate), 2 (tan, nat) y 1 (bat), y la clave \"aet\" existe. Es la respuesta.","Cada palabra se agrupa por sus letras ordenadas; \"eat\", \"tea\" y \"ate\" comparten la clave \"aet\".","Hay tres grupos, no dos.","La lista de tamaños se ordena de forma ascendente con Collections.sort."],
["En el LinkedHashMap, \"w\" es el primer carácter con contador 1; en \"aabb\" no hay ninguno y devuelve null. Es la respuesta.","\"i\" aparece después de \"w\".","\"s\" aparece 3 veces en \"swiss\".","El método devuelve null; concatenar null con un String no lanza excepción."],
["BFS recorre por niveles (A, B, C, D) y DFS baja primero por B hasta D antes de volver a C. Es la respuesta.","DFS no recorre por niveles.","BFS visita C antes que D.","Están intercambiados."],
["La clave 2 fue la menos usada y se eliminó.","La clave 1 se leyó antes de insertar 3, por lo que se conserva.","Al leer la clave 1 pasa a ser la más reciente, así que al añadir 3 se elimina 2. Es la respuesta.","El orden de iteración va del menos reciente al más reciente: [1, 3]."],
["El nodo 1 ahora apunta a null, no a 2.","No hay desreferencia nula: r.next.next.val es el nodo 1.","Los enlaces se invierten y el nodo original 1 pasa a ser la cola, con next = null. Es la respuesta.","La lista queda invertida, así que la cabeza es 3."]
];
