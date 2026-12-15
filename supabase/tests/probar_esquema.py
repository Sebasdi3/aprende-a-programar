#!/usr/bin/env python3
"""Pruebas del esquema del servidor contra un PostgreSQL local.

Crea una base de datos desechable, aplica un "stub" de Supabase (roles y
esquema auth), aplica TODAS las migraciones de supabase/migrations y comprueba
permisos, RLS, orden estricto, idempotencia, racha y sincronización.

Uso:
    pip install psycopg2-binary
    python3 supabase/tests/probar_esquema.py "host=localhost user=postgres password=test"

(La cadena de conexión debe ser de un superusuario; la base de pruebas se
llama programapp_test y se borra y recrea cada vez.)
"""
import glob
import json
import os
import sys
import uuid
from datetime import datetime, timedelta, timezone

import psycopg2
import psycopg2.errors

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
DSN_ADMIN = sys.argv[1] if len(sys.argv) > 1 else "host=localhost user=postgres password=test"
DB = "programapp_test"

fallos = []
pasadas = 0


# ---------------------------------------------------------------- utilidades
def conectar(dbname):
    c = psycopg2.connect(DSN_ADMIN + f" dbname={dbname}")
    c.autocommit = True
    return c


def q(sql, params=None, rol=None, uid=None):
    """Ejecuta sql como `rol` (anon/authenticated/service_role) y usuario uid."""
    cur = conn.cursor()
    try:
        if rol:
            cur.execute("select set_config('request.jwt.claims', %s, false)",
                        (json.dumps({"sub": str(uid), "role": rol}) if uid else "",))
            cur.execute(f"set role {rol}")
        cur.execute(sql, params)
        return cur.fetchall() if cur.description else None
    finally:
        cur.execute("reset role")
        cur.execute("select set_config('request.jwt.claims', '', false)")


def err(sql, params=None, rol=None, uid=None):
    """Ejecuta sql esperando un error. Devuelve la excepción."""
    try:
        q(sql, params, rol, uid)
    except psycopg2.Error as e:
        return e
    raise AssertionError(f"Se esperaba un error y no hubo: {sql[:80]}")


def prueba(f):
    global pasadas
    try:
        f()
        pasadas += 1
        print(f"  ok   {f.__name__}")
    except Exception as e:  # noqa: BLE001
        fallos.append((f.__name__, repr(e)))
        print(f"  FALLA {f.__name__}: {e!r}")
    return f


def contenido(lid, titulo="T", teoria="teoría", n=3):
    return json.dumps({"id": lid, "title": titulo, "theory": teoria,
                       "exercises": [{"type": "multiple_choice", "question": f"p{i}",
                                      "options": ["a", "b"], "answer": 0} for i in range(n)]})


def nuevo_usuario(tz=None):
    uid = uuid.uuid4()
    q("insert into auth.users (id, email) values (%s, %s)", (str(uid), f"{uid}@x.test"))
    if tz:
        q("update public.profiles set timezone = %s where user_id = %s",
          (tz, str(uid)), rol="authenticated", uid=uid)
    return uid


def completar(uid, lid, ok=3, total=5, cuando=None):
    return q("select public.complete_lesson(%s, %s, %s, %s)",
             (lid, ok, total, cuando), rol="authenticated", uid=uid)[0][0]


ahora = datetime.now(timezone.utc)

# ------------------------------------------------------------------- montaje
print("Montando base de datos de pruebas…")
admin = psycopg2.connect(DSN_ADMIN + " dbname=postgres")
admin.autocommit = True
with admin.cursor() as c:
    c.execute(f"drop database if exists {DB} with (force)")
    c.execute(f"create database {DB}")
admin.close()
conn = conectar(DB)
with conn.cursor() as c:
    c.execute(open(os.path.join(AQUI, "stub_supabase.sql"), encoding="utf-8").read())
    for ruta in sorted(glob.glob(os.path.join(RAIZ, "supabase", "migrations", "*.sql"))):
        c.execute(open(ruta, encoding="utf-8").read())
        print("  migración aplicada:", os.path.basename(ruta))

# Contenido de prueba (como superusuario, equivale a service_role).
q("insert into public.courses (id, name, position) values ('curso-a','Curso A',1),('curso-b','Curso B',2),('curso-c','Curso C (pronto)',3)")
q("insert into public.course_sections values ('curso-a',1,'Inicio'),('curso-a',3,'Final')")
for i in (1, 2, 3):
    q("insert into public.lessons (id, course_id, position, title, content) values (%s,'curso-a',%s,%s,%s)",
      (f"curso-a-0{i}", i, f"A{i}", contenido(f"curso-a-0{i}", f"A{i}")))
q("insert into public.lessons (id, course_id, position, title, content) values ('curso-b-01','curso-b',1,'B1',%s)",
  (contenido("curso-b-01", "B1"),))
A1, A2, A3, B1 = "curso-a-01", "curso-a-02", "curso-a-03", "curso-b-01"

print("Pruebas:")


# ------------------------------------------------------------------ contenido
@prueba
def contenido_publico_solo_lectura():
    assert len(q("select id from public.lessons", rol="anon")) == 4
    assert len(q("select id from public.courses", rol="anon")) == 3
    assert len(q("select * from public.course_sections", rol="anon")) == 2
    assert q("select value from public.app_config where key='min_app_version'", rol="anon")
    for rol, uid in (("anon", None), ("authenticated", uuid.uuid4())):
        for sql in ("insert into public.lessons (id, course_id, position, title, content) values ('x-01','curso-a',9,'x','{}')",
                    "update public.lessons set title = 'hack'",
                    "delete from public.lessons",
                    "update public.courses set name = 'hack'",
                    "update public.app_config set value = '1'"):
            assert err(sql, rol=rol, uid=uid).pgcode == "42501", (rol, sql)


@prueba
def catalogo_no_trae_contenido():
    cols = [d[0] for d in (lambda c: (c.execute("select * from public.lesson_catalog limit 1"), c.description)[1])(conn.cursor())]
    assert cols == ["id", "course_id", "position", "title", "version"], cols
    assert len(q("select * from public.lesson_catalog", rol="anon")) == 4


@prueba
def anon_no_ve_datos_personales():
    for t in ("profiles", "lesson_progress", "activity_days"):
        assert err(f"select * from public.{t}", rol="anon").pgcode == "42501", t
    for f in ("public.my_streak()", "public.delete_my_account()"):
        assert err(f"select {f}", rol="anon").pgcode == "42501", f


@prueba
def lecciones_despublicadas_y_cursos_ocultos():
    q("update public.lessons set published = false where id = %s", (A3,))
    assert len(q("select id from public.lessons", rol="anon")) == 3
    assert len(q("select id from public.lesson_catalog", rol="anon")) == 3
    q("update public.lessons set published = true where id = %s", (A3,))
    q("update public.courses set published = false where id = 'curso-c'")
    assert len(q("select id from public.courses", rol="anon")) == 2
    q("update public.courses set published = true where id = 'curso-c'")
    q("update public.courses set published = false where id = 'curso-a'")
    assert q("select * from public.course_sections", rol="anon") == []
    q("update public.courses set published = true where id = 'curso-a'")


@prueba
def service_role_puede_escribir_contenido():
    q("insert into public.lessons (id, course_id, position, title, content) values ('curso-b-02','curso-b',2,'B2',%s)",
      (contenido("curso-b-02", "B2"),), rol="service_role")
    q("delete from public.lessons where id = 'curso-b-02'", rol="service_role")


@prueba
def version_sube_solo_si_cambia_el_contenido():
    v0 = q("select version, updated_at from public.lessons where id=%s", (A1,))[0]
    # Reenviar lo mismo (como hace el script de subida): nada cambia.
    q("update public.lessons set content = %s::jsonb, title = 'A1', version = 99 where id = %s",
      (contenido(A1, "A1"), A1))
    assert q("select version, updated_at from public.lessons where id=%s", (A1,))[0] == v0
    # Cambiar la teoría: sube 1 (y no se puede forzar la versión a mano).
    q("update public.lessons set content = %s::jsonb, version = 50 where id = %s",
      (contenido(A1, "A1", teoria="nueva"), A1))
    assert q("select version from public.lessons where id=%s", (A1,))[0][0] == v0[0] + 1
    # Despublicar y volver a publicar también cuentan.
    q("update public.lessons set published = false where id = %s", (A1,))
    q("update public.lessons set published = true where id = %s", (A1,))
    assert q("select version from public.lessons where id=%s", (A1,))[0][0] == v0[0] + 3
    # Cambiar solo la posición no cambia la versión (el catálogo ya trae la posición).
    q("update public.lessons set position = 7 where id = %s", (A1,))
    q("update public.lessons set position = 1 where id = %s", (A1,))
    assert q("select version from public.lessons where id=%s", (A1,))[0][0] == v0[0] + 3


@prueba
def lecciones_mal_formadas_se_rechazan():
    assert err("insert into public.lessons (id, course_id, position, title, content) values ('curso-a-09','curso-a',9,'x',%s)",
               (contenido("otro-id"),)).pgcode == "23514"
    assert err("insert into public.lessons (id, course_id, position, title, content) values ('curso-a-09','curso-a',9,'x',%s)",
               (json.dumps({"id": "curso-a-09", "title": "x", "theory": "t", "exercises": []}),)).pgcode == "23514"
    assert err("insert into public.lessons (id, course_id, position, title, content) values ('curso-a-09','curso-a',9,'x',%s)",
               (json.dumps({"id": "curso-a-09", "title": "x"}),)).pgcode == "23514"
    assert err("insert into public.lessons (id, course_id, position, title, content) values ('curso-a-09','curso-a',1,'x',%s)",
               (contenido("curso-a-09"),)).pgcode == "23505"      # posición repetida en el curso
    assert err("delete from public.courses where id = 'curso-a'").pgcode == "23503"  # con lecciones: no se borra


# ------------------------------------------------------------------- cuentas
@prueba
def perfil_se_crea_solo_y_se_edita_con_limites():
    u = nuevo_usuario()
    assert q("select timezone from public.profiles where user_id=%s", (str(u),)) == [("UTC",)]
    assert len(q("select * from public.profiles", rol="authenticated", uid=u)) == 1   # solo el suyo
    q("update public.profiles set display_name='Ana', timezone='America/Bogota' where user_id=%s",
      (str(u),), rol="authenticated", uid=u)
    assert err("update public.profiles set timezone='Marte/Olimpo' where user_id=%s",
               (str(u),), rol="authenticated", uid=u).pgcode == "PT400"
    assert err("update public.profiles set display_name=%s where user_id=%s",
               ("x" * 61, str(u)), rol="authenticated", uid=u).pgcode == "23514"
    assert err("update public.profiles set user_id=%s where user_id=%s",
               (str(uuid.uuid4()), str(u)), rol="authenticated", uid=u).pgcode == "42501"
    otro = nuevo_usuario()
    q("update public.profiles set display_name='HACK' where user_id=%s", (str(otro),), rol="authenticated", uid=u)
    assert q("select display_name from public.profiles where user_id=%s", (str(otro),)) == [(None,)]
    assert err("insert into public.profiles (user_id) values (%s)", (str(uuid.uuid4()),),
               rol="authenticated", uid=u).pgcode == "42501"


@prueba
def progreso_no_se_escribe_directo():
    u = nuevo_usuario()
    for sql in ("insert into public.lesson_progress values (%s,%s,now(),now(),1,5,5)",
                "insert into public.activity_days values (%s,current_date)"):
        params = (str(u), A1) if "progress" in sql else (str(u),)
        assert err(sql, params, rol="authenticated", uid=u).pgcode == "42501", sql
    for t in ("lesson_progress", "activity_days"):
        assert err(f"update public.{t} set user_id = user_id", rol="authenticated", uid=u).pgcode == "42501"
        assert err(f"delete from public.{t}", rol="authenticated", uid=u).pgcode == "42501"


# ------------------------------------------------------------------ progreso
@prueba
def orden_estricto_y_validaciones():
    u = nuevo_usuario()
    assert err("select public.complete_lesson(%s,3,5)", (A2,), rol="authenticated", uid=u).pgcode == "PT409"
    assert err("select public.complete_lesson(%s,3,5)", (A3,), rol="authenticated", uid=u).pgcode == "PT409"
    assert err("select public.complete_lesson('nada-01',3,5)", rol="authenticated", uid=u).pgcode == "PT404"
    assert err("select public.complete_lesson(%s,6,5)", (A1,), rol="authenticated", uid=u).pgcode == "PT400"
    assert err("select public.complete_lesson(%s,-1,5)", (A1,), rol="authenticated", uid=u).pgcode == "PT400"
    assert err("select public.complete_lesson(%s,0,0)", (A1,), rol="authenticated", uid=u).pgcode == "PT400"
    # Sin sesión (rol authenticated pero sin usuario en el token).
    assert err("select public.complete_lesson(%s,3,5)", (A1,), rol="authenticated", uid=None).pgcode == "PT401"
    completar(u, A1)
    completar(u, A2)
    assert q("select count(*) from public.lesson_progress where user_id=%s", (str(u),)) == [(2,)]
    # El primer curso no condiciona al segundo: B1 es la primera de su curso.
    completar(u, B1)
    # Lección despublicada: no se puede aprobar.
    q("update public.lessons set published = false where id = %s", (A3,))
    assert err("select public.complete_lesson(%s,3,5)", (A3,), rol="authenticated", uid=u).pgcode == "PT404"
    q("update public.lessons set published = true where id = %s", (A3,))


@prueba
def repetir_es_idempotente_y_guarda_el_mejor_intento():
    u = nuevo_usuario()
    t = ahora - timedelta(hours=1)
    completar(u, A1, 3, 5, t)
    completar(u, A1, 3, 5, t)                        # reintento de red: mismo completed_at
    fila = q("select times_completed, best_first_try from public.lesson_progress where user_id=%s", (str(u),))[0]
    assert fila == (1, 3), fila
    completar(u, A1, 4, 5, t + timedelta(minutes=10))  # repetición real, mejor
    completar(u, A1, 2, 5, t + timedelta(minutes=20))  # repetición real, peor
    fila = q("select times_completed, best_first_try, total_exercises from public.lesson_progress where user_id=%s", (str(u),))[0]
    assert fila == (3, 4, 5), fila
    primera, ultima = q("select first_completed_at, last_completed_at from public.lesson_progress where user_id=%s", (str(u),))[0]
    assert primera == t and ultima == t + timedelta(minutes=20)


@prueba
def cada_cuenta_ve_solo_lo_suyo():
    a, b = nuevo_usuario(), nuevo_usuario()
    completar(a, A1)
    assert len(q("select * from public.lesson_progress", rol="authenticated", uid=a)) == 1
    assert q("select * from public.lesson_progress", rol="authenticated", uid=b) == []
    assert q("select * from public.activity_days", rol="authenticated", uid=b) == []
    assert q("select public.my_streak()", rol="authenticated", uid=b)[0][0]["streak_days"] == 0


@prueba
def fechas_se_limitan_para_no_falsear_la_racha():
    u = nuevo_usuario()
    completar(u, A1, 3, 5, ahora + timedelta(days=10))      # futuro -> ahora
    completar(u, A2, 3, 5, ahora - timedelta(days=400))     # muy antigua -> hace 30 días
    f1, f2 = [r[0] for r in q("select first_completed_at from public.lesson_progress where user_id=%s order by lesson_id", (str(u),))]
    assert f1 <= datetime.now(timezone.utc) + timedelta(minutes=1), f1
    assert datetime.now(timezone.utc) - timedelta(days=30, minutes=1) <= f2 <= datetime.now(timezone.utc) - timedelta(days=29, hours=23), f2


@prueba
def sync_ordena_acepta_y_rechaza_por_separado():
    u = nuevo_usuario()
    items = [
        {"lesson_id": A3, "correct_first_try": 5, "total_exercises": 5},
        {"lesson_id": "nada-01", "correct_first_try": 1, "total_exercises": 1},
        {"lesson_id": A1, "correct_first_try": 4, "total_exercises": 5, "completed_at": (ahora - timedelta(hours=2)).isoformat()},
        {"lesson_id": B1, "correct_first_try": "x", "total_exercises": 5},     # malformado
        {"lesson_id": A2, "correct_first_try": 3, "total_exercises": 5},
        {"lesson_id": B1, "correct_first_try": 5, "total_exercises": 5},
    ]
    r = q("select public.sync_progress(%s)", (json.dumps(items),), rol="authenticated", uid=u)[0][0]
    assert sorted(r["accepted"]) == sorted([A1, A2, A3, B1]), r
    assert {x["lesson_id"] for x in r["rejected"]} == {"nada-01", B1}, r
    assert r["streak"]["streak_days"] >= 1
    assert q("select count(*) from public.lesson_progress where user_id=%s", (str(u),)) == [(4,)]
    # Reenviar todo (reintento) no duplica lo que ya traía fecha.
    r2 = q("select public.sync_progress(%s)", (json.dumps(items[2:3]),), rol="authenticated", uid=u)[0][0]
    assert r2["accepted"] == [A1]
    assert q("select times_completed from public.lesson_progress where user_id=%s and lesson_id=%s", (str(u), A1)) == [(1,)]


@prueba
def sync_rechaza_lo_que_salta_el_orden():
    u = nuevo_usuario()
    items = [{"lesson_id": A2, "correct_first_try": 3, "total_exercises": 5},
             {"lesson_id": A3, "correct_first_try": 3, "total_exercises": 5}]
    r = q("select public.sync_progress(%s)", (json.dumps(items),), rol="authenticated", uid=u)[0][0]
    assert r["accepted"] == [] and len(r["rejected"]) == 2, r
    assert q("select count(*) from public.lesson_progress where user_id=%s", (str(u),)) == [(0,)]
    assert err("select public.sync_progress('{}')", rol="authenticated", uid=u).pgcode == "PT400"
    assert err("select public.sync_progress(%s)", (json.dumps([{"lesson_id": A1}] * 501),), rol="authenticated", uid=u).pgcode == "PT400"


# --------------------------------------------------------------------- racha
@prueba
def racha_respeta_la_zona_horaria():
    base = (ahora - timedelta(days=3)).replace(hour=23, minute=30, second=0, microsecond=0)
    t1, t2 = base, base + timedelta(hours=4)      # UTC: dos días distintos. Bogotá (UTC-5): el mismo día.
    bog, utc = nuevo_usuario("America/Bogota"), nuevo_usuario("UTC")
    for u in (bog, utc):
        completar(u, A1, 3, 5, t1)
        completar(u, A2, 3, 5, t2)
    assert q("select public.my_streak()", rol="authenticated", uid=bog)[0][0]["streak_days"] == 1
    assert q("select public.my_streak()", rol="authenticated", uid=utc)[0][0]["streak_days"] == 2


@prueba
def racha_se_congela_y_se_descongela():
    u = nuevo_usuario("UTC")
    completar(u, A1, 3, 5, ahora - timedelta(days=2))
    s = q("select public.my_streak()", rol="authenticated", uid=u)[0][0]
    assert (s["streak_days"], s["is_frozen"], s["active_today"]) == (1, True, False), s   # congelada, no perdida
    completar(u, A2, 3, 5, ahora - timedelta(days=1))     # un día sin lección entre medias: no se pierde
    s = completar(u, A3, 3, 5, None)                      # hoy
    assert (s["streak_days"], s["is_frozen"], s["active_today"]) == (3, False, True), s
    s = completar(u, A3, 4, 5, None)                      # otra el mismo día: no suma un día más
    assert s["streak_days"] == 3, s


# ------------------------------------------------------------------- cuentas
@prueba
def borrar_cuenta_borra_todo_y_solo_lo_suyo():
    a, b = nuevo_usuario(), nuevo_usuario()
    completar(a, A1)
    completar(b, A1)
    q("select public.delete_my_account()", rol="authenticated", uid=a)
    for t, col in (("auth.users", "id"), ("public.profiles", "user_id"),
                   ("public.lesson_progress", "user_id"), ("public.activity_days", "user_id")):
        assert q(f"select count(*) from {t} where {col}=%s", (str(a),)) == [(0,)], t
        assert q(f"select count(*) from {t} where {col}=%s", (str(b),)) != [(0,)], t


# ------------------------------------------------------- privilegios exactos
@prueba
def privilegios_exactos_ademas_de_rls():
    """Segunda barrera: aunque una política RLS fallara, los permisos de
    tabla y de función tampoco deben dejar escribir ni ejecutar de más."""
    def tabla(rol, t, p):
        return q("select has_table_privilege(%s, %s, %s)", (rol, f"public.{t}", p))[0][0]

    def funcion(rol, f):
        return q("select has_function_privilege(%s, %s, 'execute')", (rol, f))[0][0]

    contenido_t = ["courses", "course_sections", "lessons", "app_config", "lesson_catalog"]
    personal_t = ["profiles", "lesson_progress", "activity_days"]
    for rol in ("anon", "authenticated"):
        for t in contenido_t + personal_t:
            for p in ("insert", "delete", "truncate", "references", "trigger"):
                assert not tabla(rol, t, p), f"{rol} tiene {p} sobre {t}"
        for t in ("lesson_progress", "activity_days", "courses", "course_sections", "lessons", "app_config"):
            assert not tabla(rol, t, "update"), f"{rol} tiene update sobre {t}"
    for t in contenido_t:
        assert tabla("anon", t, "select") and tabla("authenticated", t, "select"), t
    for t in personal_t:
        assert not tabla("anon", t, "select"), f"anon lee {t}"
        assert tabla("authenticated", t, "select"), t
    # El permiso de update de profiles es por columna (no de tabla entera):
    assert not tabla("authenticated", "profiles", "update")
    assert q("select has_any_column_privilege('authenticated','public.profiles','update')")[0][0]
    # Solo dos columnas de perfil son editables:
    cols = q("select column_name from information_schema.column_privileges "
             "where grantee='authenticated' and table_name='profiles' and privilege_type='UPDATE' order by 1")
    assert cols == [("display_name",), ("timezone",)], cols
    for f in ("public.my_streak()", "public.complete_lesson(text,int,int,timestamptz)",
              "public.sync_progress(jsonb)", "public.delete_my_account()"):
        assert not funcion("anon", f), f"anon ejecuta {f}"
        assert funcion("authenticated", f), f
    assert not funcion("authenticated", "private.register_completion(uuid,text,int,int,timestamptz)")
    assert not q("select has_schema_privilege('anon','private','usage') or has_schema_privilege('authenticated','private','usage')")[0][0]


# ------------------------------------------------------------------- resumen
print(f"\n{pasadas} pruebas pasaron, {len(fallos)} fallaron.")
for nombre, e in fallos:
    print(f" - {nombre}: {e}")
sys.exit(1 if fallos else 0)
