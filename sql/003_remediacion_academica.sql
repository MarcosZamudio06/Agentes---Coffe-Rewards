-- Evidencia interna de pago externo. Las filas históricas permanecen sin evidencia retroactiva.
ALTER TABLE compras
    ADD COLUMN IF NOT EXISTS pago_confirmado_en TIMESTAMPTZ,
    ADD COLUMN IF NOT EXISTS pago_confirmado_por VARCHAR(40);

ALTER TABLE referencias_pendientes
    ADD COLUMN IF NOT EXISTS pago_confirmado_en TIMESTAMPTZ,
    ADD COLUMN IF NOT EXISTS pago_confirmado_por VARCHAR(40);

DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conrelid = 'compras'::regclass AND conname = 'compras_evidencia_pago'
    ) THEN
        ALTER TABLE compras ADD CONSTRAINT compras_evidencia_pago
            CHECK (
                (pago_confirmado_en IS NULL) = (pago_confirmado_por IS NULL)
                AND (pago_confirmado_por IS NULL OR btrim(pago_confirmado_por) <> '')
            );
    END IF;
    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conrelid = 'referencias_pendientes'::regclass AND conname = 'referencias_evidencia_pago'
    ) THEN
        ALTER TABLE referencias_pendientes ADD CONSTRAINT referencias_evidencia_pago
            CHECK (
                (pago_confirmado_en IS NULL) = (pago_confirmado_por IS NULL)
                AND (pago_confirmado_por IS NULL OR btrim(pago_confirmado_por) <> '')
            );
    END IF;
END;
$$;

-- El vínculo impide asociar una solicitud con un canje de otro cliente, recompensa u operación.
CREATE UNIQUE INDEX IF NOT EXISTS canjes_identidad_solicitud
    ON canjes (id, cliente_id, recompensa_id, operacion);

CREATE TABLE IF NOT EXISTS solicitudes_canjes (
    operacion UUID PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES clientes (id),
    recompensa_id INTEGER NOT NULL REFERENCES recompensas (id),
    costo_solicitado INTEGER NOT NULL CHECK (costo_solicitado > 0),
    fecha TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    canje_id INTEGER UNIQUE,
    confirmada_por VARCHAR(40),
    CHECK (
        (canje_id IS NULL) = (confirmada_por IS NULL)
        AND (confirmada_por IS NULL OR btrim(confirmada_por) <> '')
    ),
    FOREIGN KEY (canje_id, cliente_id, recompensa_id, operacion)
        REFERENCES canjes (id, cliente_id, recompensa_id, operacion)
);

CREATE INDEX IF NOT EXISTS solicitudes_canjes_cliente_fecha
    ON solicitudes_canjes (cliente_id, fecha DESC, operacion);
