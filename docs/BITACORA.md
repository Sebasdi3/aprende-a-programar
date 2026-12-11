# Bitácora de ProgramApp

Registro detallado de lo que se decidió y se hizo, para poder retomar el proyecto en una conversación nueva sin explicar todo desde cero. **Se actualiza en cada cambio**: lo más reciente va al final de la sección "Historial".

Si empiezas una conversación nueva: lee este archivo completo, luego `docs/FORMATO-LECCIONES.md`, `docs/ARQUITECTURA.md` y `docs/TEMARIO.md`.

---

## 1. Qué es el proyecto

App móvil (Flutter, Android primero) para aprender a programar, con lecciones y ejercicios de dificultad creciente. Repositorio: `Sebasdi3/aprende-a-programar` (privado). El APK se compila con GitHub Actions (`.github/workflows/build-apk.yml`).

Dueño: Sebastiam (estudiante de Informática). Todo el texto de la app y de las lecciones va **en español**.

## 2. Requisitos y decisiones del dueño (no cambiar sin preguntar)

**Funcionamiento**
- Debe funcionar **sin internet**.
- La app **descarga las clases de noche, cerca de la 1:00 a. m.**, pidiéndolas a un **servidor** donde está alojado todo el material. Solo con Wi-Fi; si falla, reintenta al abrir la app; además hay un botón para bajar un curso completo cuando se quiera. (Android no garantiza la hora exacta.)
- Servidor: **Supabase**.
- Cuenta con **correo y contraseña** para guardar el progreso.

**Estructura del contenido**
- Cada lección tiene **3 a 5 ejercicios con dificultad creciente**, y **cada lección debe usar lo aprendido en la anterior**.
- **Cursos libres** (se puede abrir cualquiera), pero **lecciones estrictas**: sin aprobar una no se ve la siguiente.
- Para aprobar una lección: los ejercicios fallados **se repiten al final hasta acertarlos**.
- Ruta de cursos (orden del temario): Lógica y estructuras de datos → Git, GitHub y consola → Python → PHP → SQL → HTML y CSS → JavaScript → Laravel → Java → COBOL → Fortran. Detalle en `docs/TEMARIO.md`.
- Las lecciones las **redacta Claude** y el dueño las revisa. Primero se redactan 3 cursos completos: **Lógica, Python, y Git y consola**.

**Ejercicios**
- Quiere los 4 tipos: opción múltiple (incluye "predecir la salida"), completar el código, ordenar líneas y escribir código.
- **No hace falta ejecutar el código**: basta saber si el código escrito da el resultado esperado. Ver la ejecución real queda para una actualización futura.

**Juego**
- **Racha diaria**: cuenta mínimo 1 lección aprobada al día. El día que no se hace una lección la racha **se congela** (no se pierde) y **se descongela al hacer una lección**.

**Diseño visual**
- Primero se probó estilo Mimo (oscuro y morado) y estilo Coddy.tech; **eligió el estilo Coddy.tech**: fondo casi negro, acento verde, bordes finos, letra de editor para el código, editor con barra de símbolos y consola de pruebas.
- Las maquetas (10 pantallas Mimo + 6 pantallas Coddy) están en un diseño de claude.ai llamado "Pantallas de ProgramApp" (enlace privado del dueño: https://claude.ai/artifact/J6vCxbKe5WchG1nBHF2ppU). Las pantallas Coddy son las de nombre `Coddy*` (C1 a C6).

## 3. Estructura del repositorio

```
lib/
  main.dart                 arranque; usa el tema de theme.dart
  theme.dart                colores (AppColors) y tema oscuro (buildAppTheme)
  data/
    models.dart             Exercise (4 tipos), Lesson, Course
    content_repository.dart lee index.json y las lecciones desde assets
    progress_store.dart     guarda las lecciones completadas (shared_preferences)
    code_matcher.dart       compara el código escrito con las soluciones
  screens/
    route_screen.dart       "Cursos": lista de cursos
    course_screen.dart      ruta del curso: lecciones con candado
    lesson_screen.dart      teoría (usa TheoryView)
    exercise_screen.dart    cola de ejercicios, barra de progreso, resultado
  widgets/
    code_block.dart         panel de código y estilo de código
    theory_view.dart        dibuja la teoría (párrafos, `código`, bloques ```)
    exercise_views.dart     las 4 vistas de ejercicio + ExerciseController
assets/content/
  index.json                cursos y orden de lecciones
  logica/ git-github/ python/   lecciones en JSON
docs/
  BITACORA.md               este archivo
  FORMATO-LECCIONES.md      formato JSON de lecciones y ejercicios
  ARQUITECTURA.md           decisiones técnicas iniciales
  TEMARIO.md                temario completo de los 11 cursos
tools/
  python_lessons.py         genera y VERIFICA (ejecutando Python) las lecciones de Python
test/
  widget_test.dart          flujo Cursos → Python → lecciones
  code_matcher_test.dart    pruebas de la comparación de código
```

## 4. Cómo funciona (resumen técnico)

- **Pantallas:** Cursos → Ruta del curso → Teoría → Ejercicios → Resultado. La ruta marca cada lección como aprobada, actual (borde verde, botón "Empezar") o bloqueada (candado).
- **Ejercicios:** `ExerciseScreen` mantiene una cola de índices. Cada ejercicio se dibuja con una vista (`exercise_views.dart`) que se comunica con la barra inferior mediante un `ExerciseController` (`canCheck`, `checked`, `correct`, `evaluate`). Si se falla, el ejercicio pasa al final de la cola. Cuando la cola queda vacía, se guarda la lección como completada.
- **Completada:** se guarda el `id` de la lección en `shared_preferences` (solo local por ahora).
- **Escribir código:** no se ejecuta; `matchesSolution` normaliza ambos textos y los compara (ver `FORMATO-LECCIONES.md`).

## 5. Historial de cambios

### v0.1 — prototipo inicial
- Pantallas básicas con datos fijos, Flutter + Material.

### v0.2 — contenido desde JSON y progreso local
- Las lecciones se leen de `assets/content/` y el progreso se guarda en el teléfono (`shared_preferences`).
- Cursos con lecciones de ejemplo: Lógica 1, Git y GitHub 1, Python 1 (todas de opción múltiple). Los otros 8 cursos figuran como "Próximamente".

### Diseño — 2026-12-10 / 2026-12-11
- Se consultó al dueño y se definieron los requisitos de la sección 2.
- Se hicieron maquetas estilo Mimo y estilo Coddy en claude.ai; el dueño eligió **Coddy**.

### Rediseño estilo Coddy (rama `diseno-coddy`)
- Nuevo `lib/theme.dart`: paleta (fondo `#0D1117`, panel `#161B22`, borde `#30363D`, acento verde `#3DDC97`, error `#FF7B72`, código `#79C0FF`) y tema oscuro único.
- Pantalla de cursos: tarjetas con símbolo (`Py`, `{ }`, `>_`…) y barra de avance; cursos sin lecciones con candado y "Próximamente". Título cambiado de "Mi ruta" a "Cursos" (se actualizó el test).
- Ruta del curso con **lecciones estrictas** (candado hasta aprobar la anterior).
- Ejercicios con barra de progreso, **repetición de los fallados al final** y pantalla "¡Lección aprobada!" con "N de M a la primera".
- Sin compilar ni probar en este entorno (no hay Flutter); la verificación real es el workflow del APK.

### Lecciones y 4 tipos de ejercicio (esta tanda, rama `diseno-coddy`)
- **Formato nuevo** (ver `docs/FORMATO-LECCIONES.md`): `models.dart` ahora tiene `Exercise` sellada con `MultipleChoiceExercise` (con `code` opcional), `FillBlankExercise`, `OrderLinesExercise` y `WriteCodeExercise`. Los tipos desconocidos se ignoran.
- **Vistas nuevas** en `lib/widgets/exercise_views.dart`: opción múltiple, completar con fichas (tocar ficha para llenar un hueco, tocar el hueco para quitarla), ordenar líneas (arrastrando con el asa), escribir código (editor con barra de símbolos `( ) " " : = [ ] ⇥` y ejemplos de entrada/salida; si falla muestra pista y una solución).
- `lib/data/code_matcher.dart` + `test/code_matcher_test.dart`: comparación de código sin ejecutarlo.
- `TheoryView`: la teoría ahora admite `` `código` `` en línea y bloques ``` ```.
- **Python, lecciones 1 a 5 redactadas** (`assets/content/python/leccion-01..05.json`, 5 ejercicios cada una: opción, completar, ordenar, escribir, escribir más difícil): 1 Hola mundo, 2 Variables y tipos, 3 Entrada y salida, 4 Operadores, 5 Cadenas y f-strings. Cada una reutiliza lo anterior (variables → input → operadores con `int(input())` → f-strings y `len`).
- **Verificadas ejecutando Python real**: cada solución con cada ejemplo da la salida esperada, las salidas de los ejercicios de predecir coinciden con la opción correcta, y el orden de cada ejercicio de ordenar es único (se probaron todas las permutaciones).
- `index.json`: el curso Python ahora lista las 5 lecciones.
- `tools/python_lessons.py`: script que genera los JSON de Python y los verifica.
- Esta bitácora y `docs/FORMATO-LECCIONES.md` creados.
- **Sin compilar**: igual que arriba, no se pudo ejecutar Flutter aquí; puede haber errores de compilación o de diseño que aparezcan en el primer build.

## 6. Pendiente (en este orden sugerido)

1. Revisar el primer build del APK de la rama `diseno-coddy` y corregir errores de compilación/visuales.
2. **Más lecciones:** Python 6 en adelante (temario en `docs/TEMARIO.md`; las marcadas ★ llevan explicación más detallada, traza paso a paso y errores comunes); **Lógica y estructuras de datos** y **Git, GitHub y consola**, que hoy tienen solo una lección con ejercicios de opción múltiple y hay que rehacerlas con el formato nuevo. Meta acordada: primero 5 lecciones por cada uno de los 3 cursos.
3. Cuentas (correo y contraseña) y progreso en **Supabase**.
4. **Descarga nocturna** (~1:00 a. m., solo Wi-Fi, reintento al abrir, botón de bajar curso) y lecciones guardadas localmente.
5. **Racha** con congelación (pantalla de perfil/racha de las maquetas Coddy).
6. Resaltado de sintaxis en los bloques de código.
7. A futuro: ejecutar el código de verdad para mostrar el resultado.

## 7. Cómo trabajar las lecciones nuevas

1. Escribir la lección en el formato de `docs/FORMATO-LECCIONES.md`: 5 ejercicios de menor a mayor dificultad (opción/predecir → completar → ordenar → escribir → escribir integrador que mezcle lo anterior).
2. **Probar todo con el lenguaje real** antes de publicar (`tools/python_lessons.py` lo hace para Python): soluciones con sus ejemplos, salidas de los ejercicios de predecir, y que el orden de los ejercicios de ordenar sea único.
3. Agregar el archivo a `assets/content/index.json` (el orden importa: es el orden estricto de las lecciones).
4. Anotar la lección en esta bitácora.

## 8. Notas

- El sistema de este entorno no tiene Flutter; los cambios se han escrito sin compilar. Probar siempre con el workflow "Build APK" o con `flutter test` en local.
- Todo se sube a ramas (hoy `diseno-coddy`), no directo a `main`.
