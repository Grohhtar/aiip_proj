DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    age INTEGER
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER NOT NULL,
    product TEXT NOT NULL,
    price REAL NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY(user_id) REFERENCES users(id)
);

INSERT INTO users (id, name, email, age) VALUES
    (1, 'Ivan', 'ivan@mail.com', 25),
    (2, 'Anna', 'anna@mail.com', 32),
    (3, 'Petr', 'petr@mail.com', 41),
    (4, 'Olga', 'olga@mail.com', 29);

INSERT INTO orders (id, user_id, product, price, created_at) VALUES
    (1, 1, 'Keyboard', 99.90, '2024-01-10'),
    (2, 2, 'Mouse', 25.50, '2024-02-11'),
    (3, 2, 'Monitor', 199.00, '2024-02-20'),
    (4, 3, 'Laptop Stand', 45.00, '2024-03-05');
