"""Lección 28 del curso de SQL: mini-proyecto de ventas y reportes."""
from comun import *

# ---------------------------------------------------------------- 28 (MySQL) — proyecto 2
V_VENTAS = "CREATE VIEW v_ventas AS\nSELECT p.id AS pedido, p.cliente_id, p.fecha, p.estado,\n       SUM(d.cantidad * pr.precio) AS total\nFROM pedidos p\nJOIN detalle_pedido d ON d.pedido_id = p.id\nJOIN productos pr ON pr.id = d.producto_id\nGROUP BY p.id, p.cliente_id, p.fecha, p.estado;"
t = P(
"Segundo proyecto: los números de la tienda. La dueña quiere saber cuánto vendió, cuándo y a quién. Siguiendo el método de la lección anterior: el negocio ya está entendido (los pedidos y sus líneas), las tablas ya están diseñadas y los datos de prueba son pocos para poder calcular a mano. Lo primero es resumir cada pedido en una sola fila con su total; lo usaremos tantas veces que conviene guardarlo como una vista (lección 22):",
codigo(V_VENTAS),
ej_oculto(V_VENTAS, "SELECT * FROM v_ventas ORDER BY pedido;", "my", titulo="Una fila por pedido, con su total:"),
"Comprobación a mano: el pedido 1 lleva 2 teclados de 25 y 1 mouse de 12.50, o sea 62.50. Coincide. Ahora las preguntas de la dueña. Una regla del negocio: un pedido cancelado no cuenta como venta, así que lo excluimos con `estado <> 'cancelado'`. ¿Cuánto se vendió cada mes?",
ej_oculto(V_VENTAS, "SELECT EXTRACT(MONTH FROM fecha) AS mes, COUNT(*) AS pedidos, SUM(total) AS ingresos\nFROM v_ventas\nWHERE estado <> 'cancelado'\nGROUP BY EXTRACT(MONTH FROM fecha)\nORDER BY mes;", "my"),
"¿Quiénes son los clientes que más han gastado? Hay que unir la vista con clientes:",
ej_oculto(V_VENTAS, "SELECT c.nombre, SUM(v.total) AS gastado\nFROM v_ventas v\nJOIN clientes c ON c.id = v.cliente_id\nWHERE v.estado <> 'cancelado'\nGROUP BY c.id, c.nombre\nORDER BY gastado DESC\nLIMIT 2;", "my"),
"Y una pregunta que necesita una función de ventana: ¿qué porcentaje de las ventas representa cada pedido? `SUM(total) OVER ()` calcula el total general sin colapsar las filas:",
ej_oculto(V_VENTAS, "SELECT pedido, total,\n       ROUND(100 * total / SUM(total) OVER (), 1) AS porcentaje\nFROM v_ventas\nWHERE estado <> 'cancelado'\nORDER BY pedido;", "my"),
"Fíjate cuánto SQL de las lecciones anteriores hay aquí: JOIN, GROUP BY, vistas, ventanas, fechas, filtros… Si te sientes cómodo con estas consultas, ya sabes SQL de verdad. El resto de la carrera es practicar con datos reales, leer planes con EXPLAIN y aprender las particularidades del motor que uses en cada trabajo.",
)
L = Leccion(28, "Mini-proyecto: ventas y reportes", "my", t)
L.mc("Con la vista v_ventas, ¿cuántos pedidos tienen un total mayor a 100?", "3", ["2", "4", "7"],
     codigo="SELECT COUNT(*)\nFROM v_ventas\nWHERE total > 100;", calc=unico, previo=V_VENTAS)
L.fill("Calcula cuánto se ha vendido en cada estado de pedido.",
       "SELECT estado, ___(total) AS ingresos FROM v_ventas ___ BY estado ORDER BY estado;", ["SUM", "GROUP"], ["AVG", "ORDER", "COUNT"],
       ref="SELECT estado, SUM(total) AS ingresos FROM v_ventas GROUP BY estado ORDER BY estado", previo=V_VENTAS, cols=True)
L.orden("Ordena la consulta de los 2 clientes que más han gastado (sin contar los pedidos cancelados).",
        ["SELECT c.nombre, SUM(v.total) AS gastado", "FROM v_ventas v JOIN clientes c ON c.id = v.cliente_id",
         "WHERE v.estado <> 'cancelado'", "GROUP BY c.id, c.nombre", "ORDER BY gastado DESC LIMIT 2;"], previo=V_VENTAS)
L.codigo("Muestra por mes (número del mes) cuántos pedidos hubo y cuánto se vendió, sin contar los cancelados. Columnas: mes, pedidos e ingresos. Ordena por mes. Usa la vista v_ventas.",
         ["SELECT EXTRACT(MONTH FROM fecha) AS mes, COUNT(*) AS pedidos, SUM(total) AS ingresos FROM v_ventas WHERE estado <> 'cancelado' GROUP BY EXTRACT(MONTH FROM fecha) ORDER BY mes;",
          "SELECT EXTRACT(MONTH FROM fecha) AS mes, COUNT(*) AS pedidos, SUM(total) AS ingresos FROM v_ventas WHERE estado != 'cancelado' GROUP BY EXTRACT(MONTH FROM fecha) ORDER BY mes;",
          "SELECT EXTRACT(MONTH FROM fecha) AS mes, COUNT(pedido) AS pedidos, SUM(total) AS ingresos FROM v_ventas WHERE estado <> 'cancelado' GROUP BY EXTRACT(MONTH FROM fecha) ORDER BY mes;",
          "SELECT EXTRACT(MONTH FROM fecha) AS mes, COUNT(*) AS pedidos, SUM(total) AS ingresos FROM v_ventas WHERE NOT estado = 'cancelado' GROUP BY EXTRACT(MONTH FROM fecha) ORDER BY mes;"],
         previo=V_VENTAS, cols=True, pista="Agrupa por EXTRACT(MONTH FROM fecha) y excluye el estado cancelado en el WHERE.")
L.codigo("Para cada pedido no cancelado, muestra su número (pedido), su total y qué porcentaje representa de las ventas totales con un decimal (alias porcentaje). Ordena por pedido.",
         ["SELECT pedido, total, ROUND(100 * total / SUM(total) OVER (), 1) AS porcentaje FROM v_ventas WHERE estado <> 'cancelado' ORDER BY pedido;",
          "SELECT pedido, total, ROUND(total * 100 / SUM(total) OVER (), 1) AS porcentaje FROM v_ventas WHERE estado <> 'cancelado' ORDER BY pedido;",
          "SELECT pedido, total, ROUND(100 * total / SUM(total) OVER (), 1) AS porcentaje FROM v_ventas WHERE estado != 'cancelado' ORDER BY pedido;",
          "WITH validas AS (SELECT pedido, total FROM v_ventas WHERE estado <> 'cancelado') SELECT pedido, total, ROUND(100 * total / SUM(total) OVER (), 1) AS porcentaje FROM validas ORDER BY pedido;"],
         previo=V_VENTAS, cols=True, pista="SUM(total) OVER () da el total general; filtra los cancelados en el WHERE para que no cuenten.")
L.guardar()
