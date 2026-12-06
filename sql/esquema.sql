CREATE TABLE clientes (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    codigo VARCHAR(40) NOT NULL UNIQUE CHECK (btrim(codigo) <> ''),
    nombre VARCHAR(120) NOT NULL CHECK (btrim(nombre) <> '')
);

CREATE TABLE compras (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES clientes (id),
    referencia VARCHAR(100) NOT NULL UNIQUE CHECK (btrim(referencia) <> ''),
    importe NUMERIC(12, 2) NOT NULL CHECK (importe > 0 AND importe <> 'NaN'::NUMERIC),
    fecha TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE movimientos_puntos (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    compra_id INTEGER NOT NULL UNIQUE REFERENCES compras (id),
    puntos INTEGER NOT NULL CHECK (puntos >= 0)
);
