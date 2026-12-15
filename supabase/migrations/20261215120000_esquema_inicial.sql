-- =====================================================================
-- ProgramApp · esquema inicial del servidor (Supabase / PostgreSQL)
--
-- Qué hace:
--   1. CONTENIDO: cursos, bloques y lecciones (el mismo JSON de
--      docs/FORMATO-LECCIONES.md). Lectura pública, escritura solo con
--      la clave service_role (script tools/subir_lecciones.py).
--   2. CUENTAS: perfil por usuario (se crea solo al registrarse).
--   3. PROGRESO: lecciones aprobadas y días activos (racha). El teléfono
--      NO escribe en estas tablas: usa las funciones complete_lesson y
--      sync_progress, que validan el orden estricto de las lecciones.
--
-- Cómo aplicarla: ver docs/SERVIDOR.md (SQL Editor de Supabase o CLI).
-- =====================================================================


-- ---------------------------------------------------------------------
-- 0. Esquema privado (no expuesto por la API) y utilidades
-- ---------------------------------------------------------------------

create schema if not exists private;

create function private.set_updated_at()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  new.updated_at := now();
  return new;
end;
$$;


-- ---------------------------------------------------------------------
-- 1. CONTENIDO
-- ---------------------------------------------------------------------

create table public.courses (
  id          text primary key check (id ~ '^[a-z0-9-]+$'),   -- 'python'
  name        text not null,
  position    int  not null unique check (position > 0),       -- orden en la ruta de cursos
  published   boolean not null default true,
  updated_at  timestamptz not null default now()
);
comment on table public.courses is
  'Cursos en el orden de la ruta. Un curso sin lecciones se muestra como "Próximamente".';

create trigger courses_updated_at
  before update on public.courses
  for each row execute function private.set_updated_at();

create table public.course_sections (
  course_id      text not null references public.courses(id) on delete cascade,
  from_position  int  not null check (from_position > 0),     -- número de lección donde empieza el bloque
  title          text not null,
  primary key (course_id, from_position)
);
comment on table public.course_sections is
  'Encabezados de bloque del mapa de lecciones (equivale a "sections" de index.json).';

create table public.lessons (
  id          text primary key check (id ~ '^[a-z0-9-]+$'),   -- 'python-03' (lo que se guarda como "completada")
  course_id   text not null references public.courses(id) on delete restrict,
  position    int  not null check (position > 0),             -- 1..N dentro del curso: ES el orden estricto
  title       text not null,
  content     jsonb not null,                                  -- lección completa (id, title, theory, exercises)
  version     int  not null default 1,                         -- sube sola cuando cambia el contenido
  published   boolean not null default true,                   -- false = retirada (no se borra)
  updated_at  timestamptz not null default now(),
  unique (course_id, position),
  check (jsonb_typeof(content) = 'object'),
  check (coalesce(content ->> 'id', '') = id),
  check (case when jsonb_typeof(content -> 'exercises') = 'array'
              then jsonb_array_length(content -> 'exercises') > 0
              else false end)
);
comment on table public.lessons is
  'Lecciones. content es el JSON de docs/FORMATO-LECCIONES.md. No se borran: se despublican, para no perder el progreso de nadie.';
comment on column public.lessons.version is
  'La asigna el servidor (trigger). La app compara su versión local con esta para saber qué descargar.';

-- La versión solo sube cuando cambia lo que ve la persona (contenido,
-- título o publicación). Resubir el mismo JSON no cambia nada.
create function private.lessons_touch()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  if tg_op = 'INSERT' then
    new.version    := 1;
    new.updated_at := now();
  elsif new.content   is distinct from old.content
     or new.title     is distinct from old.title
     or new.published is distinct from old.published then
    new.version    := old.version + 1;
    new.updated_at := now();
  else
    new.version    := old.version;
    new.updated_at := old.updated_at;
  end if;
  return new;
end;
$$;

create trigger lessons_touch
  before insert or update on public.lessons
  for each row execute function private.lessons_touch();

-- Catálogo liviano (sin el contenido): la app lo baja entero (unas decenas
-- de filas) y compara versiones para decidir qué lecciones descargar.
create view public.lesson_catalog
with (security_invoker = true) as
  select id, course_id, position, title, version
  from public.lessons;

-- Ajustes globales (p. ej. versión mínima de la app que entiende el formato).
create table public.app_config (
  key         text primary key,
  value       jsonb not null,
  updated_at  timestamptz not null default now()
);
create trigger app_config_updated_at
  before update on public.app_config
  for each row execute function private.set_updated_at();

insert into public.app_config (key, value) values
  ('min_app_version', '"0.0.0"');   -- subirla cuando un cambio de formato rompa apps viejas


-- ---------------------------------------------------------------------
-- 2. CUENTAS
-- ---------------------------------------------------------------------

create table public.profiles (
  user_id       uuid primary key references auth.users(id) on delete cascade,
  display_name  text check (char_length(display_name) <= 60),
  timezone      text not null default 'UTC',   -- define cuándo empieza "hoy" para la racha
  created_at    timestamptz not null default now(),
  updated_at    timestamptz not null default now()
);
comment on table public.profiles is
  'Un perfil por cuenta. El correo vive en auth.users (no se copia aquí).';

create trigger profiles_updated_at
  before update on public.profiles
  for each row execute function private.set_updated_at();

-- Rechaza zonas horarias que PostgreSQL no conoce.
create function private.profiles_check_timezone()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  begin
    perform now() at time zone new.timezone;
  exception when others then
    raise exception 'Zona horaria no válida: %', new.timezone using errcode = 'PT400';
  end;
  return new;
end;
$$;

create trigger profiles_check_timezone
  before insert or update of timezone on public.profiles
  for each row execute function private.profiles_check_timezone();

-- Crea el perfil automáticamente al registrarse.
create function private.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  insert into public.profiles (user_id) values (new.id)
  on conflict do nothing;
  return new;
end;
$$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function private.handle_new_user();


-- ---------------------------------------------------------------------
-- 3. PROGRESO
-- ---------------------------------------------------------------------

create table public.lesson_progress (
  user_id             uuid not null references auth.users(id) on delete cascade,
  lesson_id           text not null references public.lessons(id) on delete restrict,
  first_completed_at  timestamptz not null,
  last_completed_at   timestamptz not null,
  times_completed     int  not null default 1 check (times_completed >= 1),
  best_first_try      int  not null check (best_first_try >= 0),   -- ejercicios acertados a la primera (mejor intento)
  total_exercises     int  not null check (total_exercises > 0),
  primary key (user_id, lesson_id),
  check (best_first_try <= total_exercises),
  check (last_completed_at >= first_completed_at)
);
comment on table public.lesson_progress is
  'Lecciones aprobadas por persona. Solo se escribe con complete_lesson / sync_progress.';

-- Un día con al menos una lección aprobada (en la zona horaria del perfil).
create table public.activity_days (
  user_id  uuid not null references auth.users(id) on delete cascade,
  day      date not null,
  primary key (user_id, day)
);
comment on table public.activity_days is
  'Fuente de verdad de la racha. La racha se calcula (my_streak), así que cambiar la regla no obliga a migrar datos.';


-- ---------------------------------------------------------------------
-- 4. FUNCIONES DE PROGRESO
-- ---------------------------------------------------------------------

-- Registra una lección aprobada. Es la ÚNICA ruta de escritura del progreso.
--  * Orden estricto: exige tener aprobada la lección anterior del curso.
--  * Idempotente: reenviar el mismo (lección, completed_at) no cuenta dos veces
--    (importante para reintentos tras fallos de red).
--  * Fecha: la manda el teléfono (puede estar sin conexión). Se limita a
--    [ahora - 30 días, ahora + 5 min] para que no se pueda falsear la racha.
create function private.register_completion(
  p_user     uuid,
  p_lesson   text,
  p_correct  int,
  p_total    int,
  p_at       timestamptz
)
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_lesson  public.lessons%rowtype;
  v_prev    text;
  v_old     public.lesson_progress%rowtype;
  v_at      timestamptz;
  v_tz      text;
  v_better  boolean;
begin
  if p_user is null then
    raise exception 'Hay que iniciar sesión' using errcode = 'PT401';
  end if;

  select * into v_lesson from public.lessons where id = p_lesson and published;
  if not found then
    raise exception 'La lección % no existe o no está publicada', p_lesson using errcode = 'PT404';
  end if;

  if p_total is null or p_total < 1 or p_correct is null
     or p_correct < 0 or p_correct > p_total then
    raise exception 'Resultado no válido (% de %)', p_correct, p_total using errcode = 'PT400';
  end if;

  v_at := coalesce(p_at, now());
  if v_at > now() + interval '5 minutes' then v_at := now(); end if;
  if v_at < now() - interval '30 days'   then v_at := now() - interval '30 days'; end if;

  select * into v_old from public.lesson_progress
   where user_id = p_user and lesson_id = p_lesson
   for update;

  if not found then
    -- Orden estricto: la lección publicada anterior del curso debe estar aprobada.
    select l.id into v_prev
      from public.lessons l
     where l.course_id = v_lesson.course_id
       and l.position  < v_lesson.position
       and l.published
     order by l.position desc
     limit 1;

    if v_prev is not null and not exists (
      select 1 from public.lesson_progress
       where user_id = p_user and lesson_id = v_prev
    ) then
      raise exception 'Primero hay que aprobar la lección %', v_prev using errcode = 'PT409';
    end if;

    insert into public.lesson_progress
      (user_id, lesson_id, first_completed_at, last_completed_at, times_completed, best_first_try, total_exercises)
    values
      (p_user, p_lesson, v_at, v_at, 1, p_correct, p_total);

  elsif v_at <> v_old.first_completed_at and v_at <> v_old.last_completed_at then
    -- Otra aprobación distinta de la ya registrada (repetir una lección).
    v_better := p_correct * v_old.total_exercises > v_old.best_first_try * p_total;
    update public.lesson_progress
       set first_completed_at = least(first_completed_at, v_at),
           last_completed_at  = greatest(last_completed_at, v_at),
           times_completed    = times_completed + 1,
           best_first_try     = case when v_better then p_correct else best_first_try end,
           total_exercises    = case when v_better then p_total   else total_exercises end
     where user_id = p_user and lesson_id = p_lesson;
  end if;

  -- Día activo (según la zona horaria del perfil).
  select timezone into v_tz from public.profiles where user_id = p_user;
  insert into public.activity_days (user_id, day)
  values (p_user, (v_at at time zone coalesce(v_tz, 'UTC'))::date)
  on conflict do nothing;
end;
$$;

-- Racha de la persona que llama.
--   streak_days: días con al menos una lección aprobada.
--   REGLA ACTUAL (decisión del dueño): un día sin lección la racha se
--   "congela" y no se pierde; al hacer una lección se "descongela".
--   Por eso la racha es el número de días activos. Si algún día se decide
--   que la racha se reinicia tras N días sin lecciones, se cambia SOLO esta
--   función; activity_days no necesita migración.
create function public.my_streak()
returns jsonb
language sql
stable
set search_path = ''
as $$
  with me as (
    select (select auth.uid()) as uid
  ),
  tz as (
    select coalesce(
             (select p.timezone from public.profiles p, me where p.user_id = me.uid),
             'UTC') as name
  ),
  today as (
    select (now() at time zone tz.name)::date as d from tz
  ),
  a as (
    select count(*)::int as n, max(day) as last_day
      from public.activity_days, me
     where user_id = me.uid
  )
  select jsonb_build_object(
    'streak_days',      a.n,
    'last_active_date', a.last_day,
    'today',            today.d,
    'active_today',     coalesce(a.last_day = today.d, false),
    'is_frozen',        coalesce(a.last_day < today.d, false)
  )
  from a, today;
$$;

-- Aprobar una lección (en línea). Devuelve la racha actualizada.
create function public.complete_lesson(
  p_lesson_id          text,
  p_correct_first_try  int,
  p_total_exercises    int,
  p_completed_at       timestamptz default null
)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
begin
  perform private.register_completion(
    (select auth.uid()), p_lesson_id, p_correct_first_try, p_total_exercises, p_completed_at);
  return public.my_streak();
end;
$$;

-- Sincronizar varias aprobaciones de una vez (cola sin conexión, o primer
-- inicio de sesión con progreso guardado solo en el teléfono).
--   p_items = [ {"lesson_id": "python-01", "correct_first_try": 4,
--                "total_exercises": 5, "completed_at": "2026-12-15T03:10:00Z"}, ... ]
-- Se procesa en orden de curso y posición (así el orden estricto se cumple
-- aunque el teléfono mande la lista desordenada). Cada elemento se acepta o
-- se rechaza por separado; una lección mala no bloquea las demás.
-- Importante: el teléfono debe guardar completed_at cuando aprueba la lección
-- y reenviar siempre ese mismo valor (así los reintentos no se duplican).
create function public.sync_progress(p_items jsonb)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_uid       uuid := (select auth.uid());
  v_item      record;
  v_accepted  jsonb := '[]'::jsonb;
  v_rejected  jsonb := '[]'::jsonb;
begin
  if v_uid is null then
    raise exception 'Hay que iniciar sesión' using errcode = 'PT401';
  end if;
  if jsonb_typeof(p_items) is distinct from 'array' then
    raise exception 'p_items debe ser una lista' using errcode = 'PT400';
  end if;
  if jsonb_array_length(p_items) > 500 then
    raise exception 'Máximo 500 elementos por llamada' using errcode = 'PT400';
  end if;

  for v_item in
    select e.value as item, e.value ->> 'lesson_id' as lesson_id
      from jsonb_array_elements(p_items) as e
      left join public.lessons l on l.id = e.value ->> 'lesson_id'
     order by l.course_id nulls last, l.position nulls last
  loop
    begin
      perform private.register_completion(
        v_uid,
        v_item.lesson_id,
        (v_item.item ->> 'correct_first_try')::int,
        (v_item.item ->> 'total_exercises')::int,
        nullif(v_item.item ->> 'completed_at', '')::timestamptz);
      v_accepted := v_accepted || to_jsonb(v_item.lesson_id);
    exception when others then
      v_rejected := v_rejected || jsonb_build_object(
        'lesson_id', v_item.lesson_id, 'reason', sqlerrm);
    end;
  end loop;

  return jsonb_build_object(
    'accepted', v_accepted,
    'rejected', v_rejected,
    'streak',   public.my_streak());
end;
$$;

-- Borrar la cuenta y todos sus datos (progreso, días activos, perfil).
create function public.delete_my_account()
returns void
language plpgsql
security definer
set search_path = ''
as $$
begin
  if (select auth.uid()) is null then
    raise exception 'Hay que iniciar sesión' using errcode = 'PT401';
  end if;
  delete from auth.users where id = (select auth.uid());
end;
$$;


-- ---------------------------------------------------------------------
-- 5. SEGURIDAD (RLS y permisos)
-- ---------------------------------------------------------------------
-- Principio: lo que no se permite explícitamente, se niega.
--  * Contenido: cualquiera con la clave anon lee lo publicado; nadie con
--    clave anon/usuario escribe. Solo service_role (que se salta RLS).
--  * Datos personales: cada cuenta ve solo lo suyo y no escribe directo.

alter table public.courses          enable row level security;
alter table public.course_sections  enable row level security;
alter table public.lessons          enable row level security;
alter table public.app_config       enable row level security;
alter table public.profiles         enable row level security;
alter table public.lesson_progress  enable row level security;
alter table public.activity_days    enable row level security;

-- Quitar los permisos por defecto de Supabase y dar solo los necesarios.
revoke all on public.courses, public.course_sections, public.lessons,
              public.app_config, public.lesson_catalog,
              public.profiles, public.lesson_progress, public.activity_days
  from anon, authenticated;

grant select on public.courses, public.course_sections, public.lessons,
                public.app_config, public.lesson_catalog
  to anon, authenticated;

grant select on public.profiles, public.lesson_progress, public.activity_days
  to authenticated;
grant update (display_name, timezone) on public.profiles to authenticated;

-- Contenido publicado: lectura pública.
create policy "cursos publicados: lectura"
  on public.courses for select to anon, authenticated
  using (published);

create policy "bloques de cursos publicados: lectura"
  on public.course_sections for select to anon, authenticated
  using (exists (select 1 from public.courses c
                  where c.id = course_id and c.published));

create policy "lecciones publicadas: lectura"
  on public.lessons for select to anon, authenticated
  using (published);

create policy "ajustes: lectura"
  on public.app_config for select to anon, authenticated
  using (true);

-- Datos personales: solo los propios.
create policy "perfil: ver el propio"
  on public.profiles for select to authenticated
  using (user_id = (select auth.uid()));

create policy "perfil: editar el propio"
  on public.profiles for update to authenticated
  using (user_id = (select auth.uid()))
  with check (user_id = (select auth.uid()));

create policy "progreso: ver el propio"
  on public.lesson_progress for select to authenticated
  using (user_id = (select auth.uid()));

create policy "días activos: ver los propios"
  on public.activity_days for select to authenticated
  using (user_id = (select auth.uid()));

-- Funciones expuestas por la API: solo cuentas con sesión.
-- (Supabase da EXECUTE a anon por defecto en funciones nuevas: se quita.)
revoke all on function public.my_streak()                                  from public, anon, authenticated;
revoke all on function public.complete_lesson(text, int, int, timestamptz) from public, anon, authenticated;
revoke all on function public.sync_progress(jsonb)                         from public, anon, authenticated;
revoke all on function public.delete_my_account()                          from public, anon, authenticated;

grant execute on function public.my_streak()                                  to authenticated;
grant execute on function public.complete_lesson(text, int, int, timestamptz) to authenticated;
grant execute on function public.sync_progress(jsonb)                         to authenticated;
grant execute on function public.delete_my_account()                          to authenticated;

-- El esquema private no es accesible desde la API.
revoke all on schema private from public, anon, authenticated;
revoke all on function private.register_completion(uuid, text, int, int, timestamptz) from public, anon, authenticated;
