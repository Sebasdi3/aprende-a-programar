# Servidor (Supabase)

El servidor guarda **tres cosas**: las lecciones que descarga la app, las cuentas (correo y contraseña) y el progreso de cada persona (lecciones aprobadas y racha). Todo vive en un proyecto de Supabase; el esquema está en `supabase/migrations/` y se prueba con `supabase/tests/`.

## 1. Decisiones de diseño

| Tema | Decisión | Por qué |
|---|---|---|
| Lecciones | Una fila por lección con el JSON completo en `lessons.content` (`jsonb`) | El formato (`docs/FORMATO-LECCIONES.md`) ya es JSON; no se rediseña. Todo el contenido actual pesa ≈ 210 KB. |
| Cambios de contenido | Cada lección tiene `version`, que **sube sola** cuando cambia el contenido, el título o la publicación | La app compara versiones y descarga solo lo que cambió. Resubir lo mismo no cambia nada. |
| Borrado | Las lecciones **no se borran**: se despublican (`published = false`) | Así nadie pierde progreso y la app sabe qué quitar. La base de datos lo impide (`on delete restrict`). |
| Orden de lecciones | `lessons.position` dentro de cada curso. El servidor exige tener aprobada la lección anterior | Es la misma regla de "lecciones estrictas" del candado de la app; el servidor evita que se salte el orden con un cliente modificado. |
| Escritura del progreso | El teléfono **no escribe en las tablas**: usa `complete_lesson` o `sync_progress` | Así se validan el orden, los resultados y las fechas en un solo lugar. |
| Racha | Se **calcula** a partir de `activity_days` (un día = al menos una lección aprobada, en la zona horaria del perfil) | Regla actual: un día sin lección **congela** la racha, no la pierde. Si la regla cambia, se cambia una función, sin migrar datos. |
| Sin conexión | `complete_lesson` y `sync_progress` aceptan la fecha en que se aprobó (`completed_at`); son **idempotentes** | Un reintento tras un fallo de red no cuenta dos veces. |
| Contenido sin cuenta | Cualquiera con la clave pública (`anon`) puede leer las lecciones **publicadas** | Permite probar la app sin registrarse. Si se prefiere exigir cuenta, se cambia `to anon, authenticated` por `to authenticated` en las políticas de lectura. |
| Borrar cuenta | `delete_my_account()` borra la cuenta y todo su progreso | Privacidad básica; la app debe ofrecerlo. |

## 2. Tablas

Contenido (lectura pública, escritura solo con la clave `service_role`):

- `courses` (`id`, `name`, `position`, `published`): los cursos en orden. Un curso sin lecciones se muestra como "Próximamente".
- `course_sections` (`course_id`, `from_position`, `title`): los encabezados de bloque del mapa (lo que hoy es `sections` en `index.json`).
- `lessons` (`id`, `course_id`, `position`, `title`, `content`, `version`, `published`, `updated_at`).
- `lesson_catalog` (vista): `lessons` **sin** `content`. Es lo que la app baja entero para saber qué hay y en qué versión.
- `app_config` (`key`, `value`): ajustes globales. Hoy solo `min_app_version`.

Datos personales (cada cuenta ve solo lo suyo y no escribe directamente):

- `profiles` (`user_id`, `display_name`, `timezone`): se crea sola al registrarse. La persona solo puede editar `display_name` y `timezone`. El correo se queda en `auth.users`.
- `lesson_progress` (`user_id`, `lesson_id`, `first_completed_at`, `last_completed_at`, `times_completed`, `best_first_try`, `total_exercises`).
- `activity_days` (`user_id`, `day`): fuente de verdad de la racha.

## 3. Funciones (lo único con lo que la app escribe progreso)

Todas exigen sesión iniciada (la clave `anon` sin sesión no puede ejecutarlas).

| Función | Para qué | Errores |
|---|---|---|
| `complete_lesson(p_lesson_id, p_correct_first_try, p_total_exercises, p_completed_at)` | Registrar una lección aprobada. Devuelve la racha actualizada. | `PT409` falta aprobar la anterior · `PT404` lección inexistente o no publicada · `PT400` resultado no válido · `PT401` sin sesión |
| `sync_progress(p_items)` | Mandar varias aprobaciones de golpe (cola sin conexión o primer inicio de sesión). Cada elemento se acepta o se rechaza por separado. Devuelve `{accepted, rejected, streak}`. | Máximo 500 elementos por llamada |
| `my_streak()` | Racha: `streak_days`, `last_active_date`, `today`, `active_today`, `is_frozen`. | |
| `delete_my_account()` | Borrar la cuenta y sus datos. | |

Reglas de las fechas (`completed_at`): el teléfono manda la hora UTC en que la persona aprobó la lección. Si viene del futuro (más de 5 min) se cambia por "ahora"; si tiene más de 30 días, se limita a "hace 30 días". Reenviar el mismo `(lección, completed_at)` no hace nada la segunda vez; otra fecha distinta cuenta como repetir la lección (suma a `times_completed` y guarda el mejor resultado).

## 4. Seguridad

- **Dos barreras**: RLS (políticas por fila) y permisos de tabla/función. Las pruebas comprueban las dos por separado.
- `anon` y `authenticated` solo tienen `select` (y `update` de dos columnas de `profiles`). Nadie con esas claves puede escribir contenido ni progreso directamente.
- Las funciones `security definer` fijan `search_path = ''` y usan nombres completos; la lógica interna vive en el esquema `private`, que la API no expone.
- **La clave `service_role` salta toda la seguridad.** Solo se usa en tu computador para `tools/subir_lecciones.py`. Nunca va en la app, ni en el repositorio, ni en un chat. La clave `anon` sí va en la app (es pública por diseño; la protegen las reglas de arriba).

## 5. Puesta en marcha (una sola vez)

1. **Crear el proyecto** en https://supabase.com/dashboard (región cercana a tus estudiantes). Guarda la contraseña de la base de datos.
2. **Aplicar el esquema.** Dos formas:
   - *Sin instalar nada:* abre **SQL Editor → New query**, pega todo `supabase/migrations/20261215120000_esquema_inicial.sql` y pulsa **Run**.
   - *Con la CLI:* `supabase link --project-ref <ref>` y `supabase db push`.
3. **Configurar el correo** en **Authentication**:
   - *Providers → Email*: activado, con **Confirm email** activado y una longitud mínima de contraseña (8 o más).
   - *URL Configuration*: la dirección a la que vuelve el enlace de confirmación / recuperación (más adelante, el enlace profundo de la app).
   - *Email Templates*: traducir al español (confirmación y recuperación de contraseña).
   - Antes de abrirlo al público, configura un **SMTP propio** (*Project Settings → Authentication*): el correo integrado de Supabase está pensado para pruebas y tiene un límite bajo de envíos.
4. **Anotar las claves** (*Project Settings → API*): la **URL**, la clave **anon / publishable** (va en la app) y la clave **service_role / secret** (solo en tu computador).
5. **Subir las lecciones** desde la raíz del repositorio:
   ```
   export SUPABASE_URL="https://xxxx.supabase.co"
   export SUPABASE_SERVICE_ROLE_KEY="..."
   python3 tools/subir_lecciones.py --dry-run     # valida sin subir
   python3 tools/subir_lecciones.py               # sube
   ```
   (También sirve un archivo `.env` en la raíz con esas dos variables; ya está en `.gitignore`.)
6. **Comprobar**: en *Table Editor* deben verse 11 cursos y 79 lecciones.

### Agregar o corregir lecciones después

Se edita el JSON en `assets/content/` como siempre (ver sección 7 de la bitácora) y se vuelve a ejecutar `python3 tools/subir_lecciones.py`. El script informa qué lecciones son nuevas y cuáles cambiaron de versión. Con `--despublicar-faltantes` retira las que ya no existen en el repo. El script valida antes de subir (ids únicos, que el `id` empiece con el id del curso, orden de archivos, `title`, `theory` y ejercicios) y no sube nada si hay problemas.

## 6. Contrato con la app (para la siguiente tanda: paquete `supabase_flutter`)

Aún **no está integrado en la app**: esto es lo que hará.

```dart
await Supabase.initialize(url: supabaseUrl, anonKey: supabaseAnonKey);
final sb = Supabase.instance.client;

// Cuentas
await sb.auth.signUp(email: email, password: password);
await sb.auth.signInWithPassword(email: email, password: password);
await sb.auth.resetPasswordForEmail(email);
await sb.from('profiles').update({'timezone': zonaDelTelefono}).eq('user_id', sb.auth.currentUser!.id);

// Catálogo (liviano) y descarga de lo que cambió
final catalogo = await sb.from('lesson_catalog').select().order('course_id').order('position');
final lecciones = await sb.from('lessons').select('id, version, content').inFilter('id', idsADescargar);

// Progreso
final racha = await sb.rpc('complete_lesson', params: {
  'p_lesson_id': 'python-03', 'p_correct_first_try': 4, 'p_total_exercises': 5,
  'p_completed_at': DateTime.now().toUtc().toIso8601String(),
});
final resultado = await sb.rpc('sync_progress', params: {'p_items': pendientes});
final aprobadas = await sb.from('lesson_progress').select('lesson_id, best_first_try, total_exercises, last_completed_at');
```

### Cómo encaja con los requisitos de la bitácora

- **Descarga nocturna / botón de bajar curso:** la app baja `lesson_catalog` (decenas de filas), compara `version` con la copia local, descarga con `lessons` solo las lecciones nuevas o cambiadas (las próximas 3 a 5 del curso en curso, o el curso completo si la persona lo pide) y borra las que ya no aparecen en el catálogo (despublicadas).
- **Aprobar sin conexión:** la app guarda localmente `{lesson_id, correct_first_try, total_exercises, completed_at}` en el momento de aprobar y lo envía con `complete_lesson`; si falla, queda en cola y se reintenta con `sync_progress`. **Siempre se reenvía el mismo `completed_at`** que se guardó al aprobar (así los reintentos no se duplican).
- **Primer inicio de sesión con progreso solo local:** hoy `ProgressStore` guarda solo los ids. Se mandan con `sync_progress` (sin `completed_at`, cuenta como hoy) y después se descarga `lesson_progress` para unir ambos lados. Un id rechazado (por saltarse el orden) se ignora.
- **Cambio de teléfono:** al iniciar sesión se lee `lesson_progress` y la ruta queda como estaba.
- **Racha:** `my_streak()` devuelve `is_frozen` (hay racha y hoy no se ha hecho una lección) y `active_today`; la pantalla de racha usa esos dos datos.
- **Versión de la app:** si se cambia el formato de lección de forma incompatible, se sube `app_config.min_app_version` y la app antigua muestra "Actualiza la app".

## 7. Pruebas

`supabase/tests/probar_esquema.py` crea una base de datos desechable en un PostgreSQL local (con un pequeño "stub" de los roles y del esquema `auth` de Supabase), aplica todas las migraciones y ejecuta 19 pruebas: permisos y RLS, versiones, orden estricto, idempotencia, fechas, zonas horarias, racha congelada, sincronización y borrado de cuenta. Se verificó además que **las pruebas fallan** si se rompe a propósito un permiso o el orden estricto.

```
pip install psycopg2-binary
python3 supabase/tests/probar_esquema.py "host=localhost user=postgres password=..."
```

Lo que **no** se probó en el entorno de desarrollo (no hay acceso a supabase.co): la capa HTTP real de Supabase (PostgREST/Auth), el envío de correos y la integración con Flutter. `tools/subir_lecciones.py` se probó contra un servidor falso que imita PostgREST. Todo eso se comprueba en el primer uso con el proyecto real (paso 6 de la puesta en marcha).

## 8. Costos y límites a tener en cuenta

- El plan gratuito **pausa el proyecto tras una semana de poca actividad** (se reanuda desde el panel, con aviso por correo antes). Los proyectos de pago no se pausan. Ver https://supabase.com/docs/guides/platform/pausing-projects.
- Según varias guías de 2026, el plan gratuito no incluye copias de seguridad automáticas y el plan Pro (25 USD/mes) sí. **Verifica las condiciones vigentes en tu panel** antes de lanzar. Hasta entonces, el contenido siempre se puede restaurar desde este repositorio con `subir_lecciones.py`; lo que no se puede reconstruir es el **progreso de las cuentas**, que es por lo que la copia de seguridad importa.
- Con ≈ 210 KB de lecciones y filas pequeñas de progreso por persona, el tamaño de la base de datos no será un problema pronto.

## 9. Decisiones abiertas (para el dueño)

1. **Racha:** con la regla actual (congelar, nunca perder) la racha es simplemente "días en que se aprobó al menos una lección" y **nunca baja**. `docs/ARQUITECTURA.md` dice "días consecutivos, con opción de congelar", que suena a otra cosa (por ejemplo, congelar solo unos días o gastar "congeladores"). Confirmar cuál es.
2. **¿Contenido sin cuenta?** Hoy se puede leer sin registrarse (sección 1).
3. **Repetir una lección** ya aprobada cuenta como día activo de la racha. ¿Debe contar solo la primera vez?
4. **Plan de Supabase** (gratis con pausas o Pro) antes de abrir la app a estudiantes.
5. **Videos y documentación descargable** (mencionados en `ARQUITECTURA.md`): irían a **Supabase Storage**; no se creó nada todavía.
