
-- 1. Create fictional customers
INSERT INTO customers (customer_name, customer_email) VALUES
    ('Aarav Sharma', 'aarav@example.com'),
    ('Diya Patel', 'diya@example.com'),
    ('Kabir Singh', 'kabir@example.com'),
    ('Meera Joshi', 'meera@example.com'),
    ('Arjun Verma', 'arjun@example.com'),
    ('Anaya Rao', 'anaya@example.com');

-- 2. Create products
INSERT INTO products (name, price) VALUES
    ('Wireless Mouse', 599.00),
    ('Mechanical Keyboard', 2499.00),
    ('USB-C Hub', 1499.00),
    ('Laptop Stand', 999.00),
    ('Webcam HD', 1899.00);

-- 3. Create orders using customer IDs
INSERT INTO orders
    (customer_id, status, total_amount, order_date)
VALUES
    (1, 'completed', 3098.00, '2026-10-05 10:30:00'),
    (2, 'completed', 599.00, '2026-10-08 14:15:00'),
    (3, 'pending', 2499.00, '2026-10-10 09:45:00'),
    (4, 'completed', 2498.00, '2026-10-12 16:20:00'),
    (5, 'cancelled', 1499.00, '2026-10-15 11:00:00'),
    (6, 'completed', 4398.00, '2026-10-18 13:10:00');

-- 4. Create order line items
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
