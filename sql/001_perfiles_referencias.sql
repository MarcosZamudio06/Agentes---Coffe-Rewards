-- El correo permanece nulo en los clientes históricos del flujo de empleado.
ALTER TABLE clientes
    ADD COLUMN IF NOT EXISTS correo VARCHAR(254)
        CHECK (correo = lower(btrim(correo)) AND correo ~ '^[^@[:space:]]+@[^@[:space:]]+[.][^@[:space:]]+$');

CREATE UNIQUE INDEX IF NOT EXISTS clientes_correo_unico ON clientes (correo);

-- La referencia consumida queda enlazada a una compra con la misma identidad.
CREATE UNIQUE INDEX IF NOT EXISTS compras_origen_identidad
    ON compras (id, cliente_id, referencia);

CREATE TABLE IF NOT EXISTS referencias_pendientes (
    referencia VARCHAR(100) PRIMARY KEY CHECK (btrim(referencia) <> ''),
    cliente_id INTEGER NOT NULL REFERENCES clientes (id),
    importe NUMERIC(12, 2) NOT NULL CHECK (importe > 0 AND importe <> 'NaN'::NUMERIC),
    fecha TIMESTAMPTZ NOT NULL,
    compra_id INTEGER UNIQUE,
    FOREIGN KEY (compra_id, cliente_id, referencia) REFERENCES compras (id, cliente_id, referencia)
);
