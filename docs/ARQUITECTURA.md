# Arquitectura y decisiones

## Decisiones tomadas

- **Plataforma:** Flutter (Android primero; escritorio después con el mismo código).
- **Servidor:** Supabase (cuentas con correo y contraseña, progreso del usuario, contenido de lecciones).
- **Idioma de la interfaz:** solo español por ahora.
- **Uso sin conexión:** la app descarga las próximas 3-5 lecciones (hacia la 1 am) y guarda la documentación de cada lenguaje localmente.
- **Progreso:** se guarda en el servidor para no perderlo al cambiar de teléfono.
- **Racha:** días consecutivos, con opción de "congelar" la racha.
- **Repo:** GitHub privado; APK compilado con GitHub Actions.

## Pantallas

1. **Mi ruta:** cursos en orden, más adelante con mapa de progreso estilo Duolingo y racha.
2. **Lección:** teoría (texto, posible video descargado).
3. **Ejercicio:** 3-5 ejercicios por lección, acumulativos (mezclan lo de lecciones anteriores).

## Contenido

- Cada lección = teoría + ejercicios. Formato propuesto en `content/*/leccion-XX.json`.
- Debe seguir la ruta estándar de cada lenguaje (hola mundo, variables, ciclos, interfaces...) hasta proyectos grandes (contaduría, caja registradora, inventario).
- Curso "Git, GitHub y consola": Git, GitHub, la consola Git Bash y GitHub Desktop.
- Incluir una lección de modularización (carpetas, `__init__.py`).

## Próximos pasos

1. Cargar lecciones desde JSON en vez de datos fijos.
2. Guardar progreso local y luego en Supabase.
3. Racha y mapa de progreso.
4. Ejercicios de código (no solo opción múltiple).
