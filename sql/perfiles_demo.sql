-- Estos perfiles no sustituyen ni modifican los clientes DEMO de TASK-006.
INSERT INTO clientes (codigo, nombre, correo) VALUES
    ('CLIENTE-ANA', 'Ana Valdés', 'ana@example.com'),
    ('CLIENTE-DIEGO', 'Diego Mena', 'diego@example.com'),
    ('CLIENTE-MARINA', 'Marina Solís', 'marina@example.com'),
    ('CLIENTE-LUCIA', 'Lucía Trejo', 'lucia@example.com'),
    ('CLIENTE-MATEO', 'Mateo Ríos', 'mateo@example.com'),
    ('CLIENTE-SOFIA', 'Sofía Alba', 'sofia@example.com'),
    ('CLIENTE-DANIEL', 'Daniel Luna', 'daniel@example.com'),
    ('CLIENTE-VALERIA', 'Valeria Soto', 'valeria@example.com'),
    ('CLIENTE-ALEX', 'Alex Vélez', 'alex@example.com'),
    ('CLIENTE-CAMILA', 'Camila Mora', 'camila@example.com')
ON CONFLICT (codigo) DO NOTHING;

-- No silenciar los conflictos de las referencias de demostración con datos previos.
DO $$
DECLARE
    usuario TEXT;
    codigo_demo TEXT;
    perfil_id INTEGER;
    correo_actual TEXT;
    colision TEXT;
BEGIN
    FOREACH usuario IN ARRAY ARRAY[
        'ana', 'diego', 'marina', 'lucia', 'mateo', 'sofia', 'daniel', 'valeria', 'alex', 'camila'
    ] LOOP
        codigo_demo := 'CLIENTE-' || upper(usuario);
        SELECT cl.id, cl.correo INTO perfil_id, correo_actual
        FROM clientes cl WHERE cl.codigo = codigo_demo;
        IF correo_actual IS DISTINCT FROM (usuario || '@example.com') THEN
            RAISE EXCEPTION 'El código de demostración % ya existe con un correo distinto.', codigo_demo
                USING HINT = 'Conserva el perfil existente y revisa la colisión antes de ejecutar la semilla.';
        END IF;

        SELECT referencia INTO colision FROM (
            SELECT c.referencia
            FROM compras c
            LEFT JOIN referencias_pendientes r ON r.referencia = c.referencia
                AND r.cliente_id = perfil_id AND r.compra_id = c.id
            WHERE (c.referencia ~ ('^HISTORICA-' || upper(usuario) || '-(0[1-9]|10)$')
                   AND c.cliente_id <> perfil_id)
                OR (c.referencia ~ ('^PENDIENTE-' || upper(usuario) || '-(0[1-9]|10)$')
                    AND r.compra_id IS NULL)
            UNION
            SELECT r.referencia FROM referencias_pendientes r
            WHERE r.referencia ~ ('^PENDIENTE-' || upper(usuario) || '-(0[1-9]|10)$')
                AND r.cliente_id <> perfil_id
        ) conflictos
        ORDER BY referencia LIMIT 1;
        IF colision IS NOT NULL THEN
            RAISE EXCEPTION 'La referencia de demostración % colisiona con registros existentes.', colision
                USING HINT = 'Conserva el historial y revisa la colisión antes de ejecutar la semilla.';
        END IF;
    END LOOP;
END;
$$;

WITH perfiles (usuario, ajuste) AS (
    VALUES ('ana', -50), ('diego', -30), ('marina', 0), ('lucia', -20),
           ('mateo', 10), ('sofia', 20), ('daniel', 30), ('valeria', 40),
           ('alex', -40), ('camila', 50)
), insertadas AS (
    INSERT INTO compras (cliente_id, referencia, importe, fecha)
    SELECT cl.id, concat('HISTORICA-', upper(p.usuario), '-', lpad(orden::text, 2, '0')),
           GREATEST(55, importe + ajuste),
           TIMESTAMPTZ '2026-12-05 17:00:00+00' - (orden - 1) * INTERVAL '2 days'
               - (abs(ajuste) % 7) * INTERVAL '1 hour'
    FROM perfiles p
    JOIN clientes cl ON cl.codigo = 'CLIENTE-' || upper(p.usuario)
        AND cl.correo = p.usuario || '@example.com'
    CROSS JOIN unnest(ARRAY[159, 240, 89, 159, 240, 320, 310, 200, 290, 320])
        WITH ORDINALITY AS tickets (importe, orden)
    ON CONFLICT (referencia) DO NOTHING
    RETURNING id, importe
)
INSERT INTO movimientos_puntos (compra_id, puntos)
SELECT id, floor(importe / 10)::integer FROM insertadas;

INSERT INTO referencias_pendientes (referencia, cliente_id, importe, fecha)
SELECT concat('PENDIENTE-', substring(cl.codigo FROM 9), '-', lpad(orden::text, 2, '0')),
       cl.id, importe, TIMESTAMPTZ '2026-12-06 17:00:00+00' - (orden - 1) * INTERVAL '2 hours'
FROM clientes cl
CROSS JOIN unnest(ARRAY[159, 55, 89, 125, 210, 320, 145, 265, 75, 185])
    WITH ORDINALITY AS tickets (importe, orden)
WHERE cl.correo IN (
    'ana@example.com', 'diego@example.com', 'marina@example.com', 'lucia@example.com',
    'mateo@example.com', 'sofia@example.com', 'daniel@example.com', 'valeria@example.com',
    'alex@example.com', 'camila@example.com'
) AND cl.codigo = 'CLIENTE-' || upper(split_part(cl.correo, '@', 1))
ON CONFLICT (referencia) DO NOTHING;
