-- Base «tienda» del curso de SQL. Generada por tools/sql_curso/exportar_base.py (no editar a mano).
CREATE TABLE clientes (
  id INT PRIMARY KEY,
  nombre VARCHAR(40) NOT NULL,
  ciudad VARCHAR(30) NOT NULL,
  correo VARCHAR(60),
  fecha_registro DATE NOT NULL
);
CREATE TABLE productos (
  id INT PRIMARY KEY,
  nombre VARCHAR(40) NOT NULL,
  categoria VARCHAR(30) NOT NULL,
  precio NUMERIC(10,2) NOT NULL,
  stock INT NOT NULL
);
CREATE TABLE pedidos (
  id INT PRIMARY KEY,
  cliente_id INT NOT NULL,
  fecha DATE NOT NULL,
  estado VARCHAR(20) NOT NULL
);
CREATE TABLE detalle_pedido (
  pedido_id INT NOT NULL,
  producto_id INT NOT NULL,
  cantidad INT NOT NULL,
  PRIMARY KEY (pedido_id, producto_id)
);
INSERT INTO clientes VALUES
 (1, 'Ana Gómez', 'Bogotá', 'ana@correo.com', '2025-01-15'),
 (2, 'Luis Pérez', 'Medellín', 'luis@correo.com', '2025-02-03'),
 (3, 'María Ruiz', 'Bogotá', NULL, '2025-03-10'),
 (4, 'Carlos Díaz', 'Cali', 'carlos@correo.com', '2025-03-22'),
 (5, 'Sofía Torres', 'Medellín', NULL, '2025-05-30'),
 (6, 'Pedro Nieto', 'Barranquilla', 'pedro@correo.com', '2026-01-08');
INSERT INTO productos VALUES
 (1, 'Teclado', 'Tecnología', 25.00, 40),
 (2, 'Mouse', 'Tecnología', 12.50, 85),
 (3, 'Monitor', 'Tecnología', 180.00, 12),
 (4, 'Cuaderno', 'Papelería', 3.20, 200),
 (5, 'Lápiz', 'Papelería', 0.80, 500),
 (6, 'Silla', 'Muebles', 95.00, 0),
 (7, 'Escritorio', 'Muebles', 140.00, 7),
 (8, 'Audífonos', 'Tecnología', 35.00, 25);
INSERT INTO pedidos VALUES
 (1, 1, '2026-01-10', 'entregado'),
 (2, 1, '2026-02-14', 'entregado'),
 (3, 2, '2026-02-20', 'enviado'),
 (4, 3, '2026-03-05', 'pendiente'),
 (5, 4, '2026-03-18', 'entregado'),
 (6, 2, '2026-04-02', 'pendiente'),
 (7, 5, '2026-04-15', 'cancelado');
INSERT INTO detalle_pedido VALUES
 (1, 1, 2), (1, 2, 1), (2, 3, 1), (3, 4, 10), (3, 5, 20), (4, 6, 1),
 (5, 1, 1), (5, 8, 2), (6, 7, 1), (6, 2, 3), (7, 3, 1);
