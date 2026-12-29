# test-bank

Banco de preguntas de práctica para certificaciones de Microsoft, AWS y GitHub, pruebas técnicas de Java y SQL, y tests de aptitudes. Es una aplicación web estática: no necesita servidor ni dependencias.

## Uso

1. Abre `index.html` en el navegador, o `java-quiz-single.html` (la misma aplicación en un solo archivo).
2. Elige una prueba y, si quieres, los temas que quieres practicar.
3. Cada intento muestra como máximo 60 preguntas al azar (`MAX_Q` en `index.html`), así que cada intento es distinto.

Tipos de pregunta:

- Opción única y opción múltiple.
- Selectores por destino (`sel`): preguntas HOTSPOT y de arrastrar y soltar. Cada destino tiene su selector con las opciones posibles.
- Ordenación (`ord:true`): cada paso tiene un selector numérico (1 = primero, 2 = segundo…). Los pasos se mezclan siempre.

## Pruebas disponibles

La lista completa y el número de preguntas están en los archivos `data-*.js`; la definición de cada prueba está en el arreglo de pruebas de `index.html`.

| Grupo | Pruebas |
|---|---|
| Java y SQL | Java 8 HackerRank, Java SoftServe (y ampliado), Java 21, SQL, Java Senior, Java BairesDev |
| Aptitudes y lógica | TestGorilla, BairesDev (resolución de problemas), Santander (comprensión verbal), HackerRank 23people |
| Certificaciones Microsoft | AI-103 (5 bancos), AI-200, DP-300, DP-600 (2 bancos), SC-900 |
| Certificaciones AWS | Cloud Practitioner, Solutions Architect Associate (SAA-C03) |
| Certificaciones GitHub | GH-600 Agentic AI Developer |
| Otras | Fundamentos de ciberseguridad e infraestructura (Alkemy) |

## Estructura

| Ruta | Contenido |
|---|---|
| `index.html` | Aplicación completa (HTML, CSS y JavaScript) y registro de pruebas |
| `data-*.js` | Datos de cada prueba. Se generan desde `scripts/bank_src/*.py` (salvo los importados) |
| `scripts/bank_src/` | Fuentes en Python de los bancos y utilidades comunes (`common.py`) |
| `scripts/import_aws.py`, `scripts/import_quiz_repo.py` | Importadores de AWS y de un repositorio de preguntas con licencia abierta |
| `build.py` | Genera `java-quiz-single.html` incrustando todos los `data-*.js` |
| `docs/correcciones-aws.md` | Correcciones de respuestas del banco de AWS |

## Formato de datos

```js
const X_Q = [{
  q: "enunciado",
  o: ["opción A", "opción B"],   // opciones (en ordenación: los pasos en el orden correcto)
  c: [1],                         // índices correctos, base 0 (vacío en ordenación)
  t: "tema",
  n: "explicación",
  code: "texto opcional",
  ord: true,                      // opcional: pregunta de ordenación
  sel: [{l:"destino", o:["opción"], c:0}]  // opcional: un selector por destino (o:[] y c:[] en la pregunta)
}];
const X_E = [];                   // explicación por opción, opcional
```

## Agregar o regenerar un banco

1. Escribe el banco en `scripts/bank_src/<nombre>.py` con `q(...)` (opción única o múltiple), `o(...)` (ordenación) y `s(...)` (selectores) de `common.py`.
2. Genera los datos: `python3 scripts/bank_src/<nombre>.py` (crea `data-<nombre>.js` en la raíz del repo; ejecútalo desde ahí).
3. Registra la prueba: agrega la etiqueta `<script src="data-<nombre>.js">` y una entrada en el arreglo de pruebas de `index.html`, y el archivo en la lista de `build.py`.
4. Regenera el archivo único: `python3 build.py`.

## Licencia

Consulta el archivo `LICENSE`.
