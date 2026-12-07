CREATE TABLE IF NOT EXISTS recompensas (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL UNIQUE CHECK (btrim(nombre) <> ''),
    descripcion VARCHAR(180) NOT NULL CHECK (btrim(descripcion) <> ''),
    costo_puntos INTEGER NOT NULL CHECK (costo_puntos > 0),
    imagen VARCHAR(180) NOT NULL CHECK (imagen ~ '^/estaticos/productos/[a-z0-9-]+[.]jpg$'),
    activa BOOLEAN NOT NULL DEFAULT true
);

CREATE TABLE IF NOT EXISTS canjes (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES clientes (id),
    recompensa_id INTEGER NOT NULL REFERENCES recompensas (id),
    puntos_descontados INTEGER NOT NULL CHECK (puntos_descontados > 0),
    fecha TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    operacion UUID NOT NULL,
    UNIQUE (cliente_id, operacion)
);

-- Conserva los créditos originales y admite un débito por canje.
ALTER TABLE movimientos_puntos
    ALTER COLUMN compra_id DROP NOT NULL,
    ADD COLUMN IF NOT EXISTS canje_id INTEGER UNIQUE REFERENCES canjes (id),
    DROP CONSTRAINT IF EXISTS movimientos_puntos_puntos_check;

DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM pg_constraint
        WHERE conrelid = 'movimientos_puntos'::regclass
            AND conname = 'movimientos_puntos_origen_signo'
    ) THEN
        ALTER TABLE movimientos_puntos ADD CONSTRAINT movimientos_puntos_origen_signo
            CHECK (
                (compra_id IS NOT NULL AND canje_id IS NULL AND puntos >= 0)
                OR (canje_id IS NOT NULL AND compra_id IS NULL AND puntos < 0)
            );
    END IF;
END;
$$;
