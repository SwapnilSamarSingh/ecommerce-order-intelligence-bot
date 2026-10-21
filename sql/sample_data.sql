
INSERT INTO products (name, price) VALUES
    ('Wireless Mouse', 599.00),
    ('Mechanical Keyboard', 2499.00),
    ('USB-C Hub', 1499.00),
    ('Laptop Stand', 999.00),
    ('Webcam HD', 1899.00);

INSERT INTO orders
    (customer_name, customer_email, status, total_amount, order_date)
VALUES
    ('Aarav Sharma', 'aarav@example.com', 'completed', 3098.00, '2026-10-05 10:30:00'),
    ('Diya Patel', 'diya@example.com', 'completed', 599.00, '2026-10-08 14:15:00'),
    ('Kabir Singh', 'kabir@example.com', 'pending', 2499.00, '2026-10-10 09:45:00'),
    ('Meera Joshi', 'meera@example.com', 'completed', 2498.00, '2026-10-12 16:20:00'),
    ('Arjun Verma', 'arjun@example.com', 'cancelled', 1499.00, '2026-10-15 11:00:00'),
    ('Anaya Rao', 'anaya@example.com', 'completed', 4398.00, '2026-10-18 13:10:00');

INSERT INTO order_items
    (order_id, product_id, quantity, unit_price)
VALUES
    (1, 1, 1, 599.00),
    (1, 2, 1, 2499.00),
    (2, 1, 1, 599.00),
    (3, 2, 1, 2499.00),
    (4, 3, 1, 1499.00),
    (4, 4, 1, 999.00),
    (5, 3, 1, 1499.00),
    (6, 2, 1, 2499.00),
    (6, 5, 1, 1899.00);
