# ProgramApp (repo: aprende-a-programar)

App para aprender a programar con lecciones y ejercicios de dificultad creciente, pensada para funcionar sin internet. Inspirada en Mimo y Coddy.tech.

## Estado

Prototipo inicial (v0.1): 3 pantallas (Mi ruta, Lección, Ejercicio) con contenido de ejemplo en `lib/data/courses.dart`.

## Ruta de cursos

Lógica y estructuras de datos → Git, GitHub y consola (Git Bash y GitHub Desktop) → Python → PHP → SQL → HTML y CSS → JavaScript → Laravel → Java → Fortran.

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
content/        lecciones en JSON (futuro: se publican en el servidor)
docs/           decisiones y arquitectura
.github/        workflow que compila el APK
```

Ver [docs/ARQUITECTURA.md](docs/ARQUITECTURA.md) y el [temario completo](docs/TEMARIO.md).
