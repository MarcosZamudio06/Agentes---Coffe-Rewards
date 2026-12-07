INSERT INTO recompensas (nombre, descripcion, costo_puntos, imagen) VALUES
    ('Espresso', 'Un shot intenso con crema dorada.', 50, '/estaticos/productos/espresso.jpg'),
    ('Cappuccino', 'Espresso con leche y espuma sedosa.', 90, '/estaticos/productos/cappuccino.jpg'),
    ('Croissant de mantequilla', 'Hojaldre dorado con mantequilla.', 120, '/estaticos/productos/croissant.jpg'),
    ('Matcha latte', 'Té verde matcha con leche sobre hielo.', 150, '/estaticos/productos/matcha.jpg'),
    ('Americano', 'Espresso alargado con agua caliente.', 60, '/estaticos/productos/americano.jpg'),
    ('Galleta de chocolate', 'Galleta horneada con trozos de chocolate.', 70, '/estaticos/productos/galleta.jpg'),
    ('Latte de vainilla', 'Espresso, leche y un toque de vainilla.', 100, '/estaticos/productos/vainilla.jpg'),
    ('Chocolate caliente', 'Cacao caliente con virutas de chocolate.', 130, '/estaticos/productos/chocolate.jpg'),
    ('Frappé de café', 'Café helado batido con crema.', 180, '/estaticos/productos/frappe.jpg'),
    ('Café y postre', 'Taza de café con una rebanada de pastel.', 250, '/estaticos/productos/cafe-postre.jpg')
ON CONFLICT (nombre) DO NOTHING;
