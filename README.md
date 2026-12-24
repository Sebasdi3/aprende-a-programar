# ProgramApp (repo: aprende-a-programar)

App para aprender a programar con lecciones y ejercicios de dificultad creciente, pensada para funcionar sin internet. Inspirada en Mimo y Coddy.tech.

## Estado

Prototipo en desarrollo. Diseño estilo Coddy.tech (oscuro, acento verde), 4 tipos de ejercicio (opción múltiple, completar, ordenar, escribir código) y lecciones estrictas. Las lecciones se leen de `assets/content/` (JSON) y el progreso se guarda en el teléfono. Python (69), Lógica y estructuras de datos (21), Git, GitHub y consola (40) y SQL con PostgreSQL y MySQL (28) están redactados y verificados por scripts, y PHP está completo (67 lecciones, cada ejemplo y solución verificado con PHP 8.3 real); nada se ha probado aún en un teléfono. El código de Python se ejecuta de verdad, sin internet (Pyodide). El historial detallado está en [docs/BITACORA.md](docs/BITACORA.md).

## Ruta de cursos

Lógica y estructuras de datos → Git, GitHub y consola (Git Bash y GitHub Desktop) → Python → PHP → SQL → HTML y CSS → JavaScript → Laravel → Java → COBOL → Fortran.

## Cómo obtener el APK

1. Sube este repo a GitHub (privado) en la rama `main`.
2. Ve a la pestaña **Actions → Build APK** (se ejecuta solo en cada push, o con "Run workflow").
3. Al terminar, descarga el artefacto `programapp-apk` y instala `app-release.apk` en tu Android.

La carpeta `android/` se genera automáticamente en el workflow.

## Desarrollo local

```bash
flutter pub get
flutter test
flutter run
```

## Estructura

```
lib/            código de la app (pantallas y datos)
assets/content/ lecciones en JSON (index.json lista los cursos y sus lecciones)
docs/           decisiones y arquitectura
.github/        workflow que compila el APK
```

Ver [docs/ARQUITECTURA.md](docs/ARQUITECTURA.md) y el [temario completo](docs/TEMARIO.md).
