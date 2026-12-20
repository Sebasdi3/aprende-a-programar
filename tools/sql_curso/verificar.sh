#!/bin/bash
# Arranca PostgreSQL 16 y MySQL 8.0 en carpetas temporales, ejecuta los bloques del curso de
# SQL (genera y VERIFICA las lecciones) y apaga los servidores.
#   Requisitos: postgresql, mysql-server, y `pip install psycopg2-binary pymysql`.
#   Uso (desde la raíz del repo, como root):  tools/sql_curso/verificar.sh [bloque_a.py ...]
set -e
AQUI=$(cd "$(dirname "$0")" && pwd)
OUTDIR=$(cd "$AQUI/../.." && pwd)/assets/content/sql
BLOQUES=("$@"); [ ${#BLOQUES[@]} -eq 0 ] && BLOQUES=($(cd "$AQUI" && ls bloque_*.py))
ROOT=$(mktemp -d); chmod 755 $ROOT
PGD=$ROOT/pg; mkdir -p $PGD; chown postgres $PGD
su postgres -c "/usr/lib/postgresql/16/bin/initdb -D $PGD -A trust -E UTF8 --locale=C.UTF-8 >/dev/null"
su postgres -c "/usr/lib/postgresql/16/bin/pg_ctl -D $PGD -o '-p 54329 -k /tmp' -l $PGD/pg.log -w start >/dev/null"
MYD=$ROOT/my; mkdir -p $MYD; chown mysql $MYD
mysqld --initialize-insecure --user=mysql --datadir=$MYD >/dev/null 2>&1
mysqld --user=mysql --datadir=$MYD --port=33069 --socket=/tmp/mysql-curso.sock --mysqlx=OFF --bind-address=127.0.0.1 --character-set-server=utf8mb4 --collation-server=utf8mb4_0900_ai_ci >$ROOT/my.log 2>&1 &
MYPID=$!
for i in $(seq 1 60); do mysqladmin -uroot -S /tmp/mysql-curso.sock ping >/dev/null 2>&1 && break; sleep 1; done
export PG_PORT=54329 PG_SOCK=/tmp MY_SOCK=/tmp/mysql-curso.sock
set +e; RC=0
python3 "$AQUI/exportar_base.py" >/dev/null
for b in "${BLOQUES[@]}"; do (cd "$AQUI" && python3 "$b" "$OUTDIR") || RC=$?; done
mysqladmin -uroot -S /tmp/mysql-curso.sock shutdown >/dev/null 2>&1; wait $MYPID 2>/dev/null
su postgres -c "/usr/lib/postgresql/16/bin/pg_ctl -D $PGD -m fast stop >/dev/null"
rm -rf $ROOT
exit $RC
