-- Ejecutar el archivo completo en una transacción (psql --single-transaction).
-- El cerrojo evita inserciones entre la comprobación y la restricción.
LOCK TABLE canjes IN ACCESS EXCLUSIVE MODE;

DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM canjes GROUP BY operacion HAVING count(*) > 1) THEN
        RAISE EXCEPTION 'No se puede migrar canjes: hay referencias QR duplicadas.'
            USING ERRCODE = '23505';
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conrelid = 'canjes'::regclass AND conname = 'canjes_operacion_global'
    ) THEN
        ALTER TABLE canjes ADD CONSTRAINT canjes_operacion_global UNIQUE (operacion);
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conrelid = 'canjes'::regclass AND conname = 'canjes_entrega_coherente'
    ) THEN
        -- El primer valor por defecto clasifica únicamente las filas ya existentes.
        ALTER TABLE canjes
            ADD COLUMN estado_entrega VARCHAR(24) NOT NULL DEFAULT 'HISTORICO_SIN_VERIFICAR',
            ADD COLUMN fecha_entrega TIMESTAMPTZ,
            ADD COLUMN empleado_entrega VARCHAR(40),
            ADD CONSTRAINT canjes_entrega_coherente CHECK (
                (estado_entrega IN ('PENDIENTE', 'HISTORICO_SIN_VERIFICAR')
                    AND fecha_entrega IS NULL AND empleado_entrega IS NULL)
                OR (estado_entrega = 'ENTREGADO'
                    AND fecha_entrega IS NOT NULL AND empleado_entrega IS NOT NULL
                    AND empleado_entrega ~ '^[a-zA-Z0-9_-]{1,40}$')
            );
    END IF;
    ALTER TABLE canjes ALTER COLUMN estado_entrega SET DEFAULT 'PENDIENTE';
END;
$$;
