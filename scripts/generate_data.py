
import random
from datetime import datetime, timedelta
from pathlib import Path

# Reproducibility: same seed = same dataset.
random.seed(42)

# Dataset size
CUSTOMER_COUNT = 1_000
PRODUCT_COUNT = 20
ORDER_COUNT = 10_000

# Keep generated data separate from existing databases.
OUTPUT_FILE = (
    Path(__file__).resolve().parent.parent
    / "sql"
    / "generated_data.sql"
)

FIRST_DATE = datetime(2025, 10, 21)
LAST_DATE = datetime(2026, 10, 20)

FIRST_NAMES = [
    "Aarav", "Diya", "Kabir", "Meera", "Arjun",
    "Anaya", "Ishaan", "Saanvi", "Rohan", "Kiara",
    "Vivaan", "Aditi", "Reyansh", "Ira", "Advik",
    "Myra", "Rahul", "Neha", "Karan", "Pooja",
]

LAST_NAMES = [
    "Sharma", "Patel", "Singh", "Joshi", "Verma",
    "Rao", "Gupta", "Mehta", "Kumar", "Das",
    "Kapoor", "Malhotra", "Nair", "Reddy", "Shah",
]

PRODUCTS = [
    ("Wireless Mouse", 59900),
    ("Mechanical Keyboard", 249900),
    ("USB-C Hub", 149900),
    ("Laptop Stand", 99900),
    ("Webcam HD", 189900),
    ("USB Flash Drive", 49900),
    ("Bluetooth Speaker", 179900),
    ("Laptop Sleeve", 79900),
    ("Monitor Light", 129900),
    ("Phone Stand", 39900),
    ("Headphones", 219900),
    ("Power Bank", 159900),
    ("Wireless Charger", 89900),
    ("Gaming Mouse Pad", 69900),
    ("HDMI Cable", 29900),
    ("Desk Lamp", 109900),
    ("Portable SSD", 499900),
    ("USB Microphone", 279900),
    ("Laptop Backpack", 199900),
    ("Webcam Cover", 9900),
]

STATUSES = ["completed", "pending", "cancelled"]
STATUS_WEIGHTS = [75, 15, 10]


def money(cents):
    """Convert integer cents into a SQL decimal value."""
    return f"{cents // 100}.{cents % 100:02d}"


def sql_text(value):
    """Escape text values for SQL string literals."""
    return "'" + value.replace("\\", "\\\\").replace("'", "''") + "'"


def insert_statement(table, columns, rows):
    """Build a multi-row INSERT statement."""
    if not rows:
        return ""

    values = ",\n".join(
        "(" + ", ".join(map(str, row)) + ")"
        for row in rows
    )

    return (
        f"INSERT INTO {table} ({columns}) VALUES\n"
        f"{values};\n\n"
    )


def main():
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    sql_parts = [
        "-- GENERATED FICTIONAL E-COMMERCE DATA",
        "-- Load only into a fresh database with schema.sql applied.",
        "-- Generated with a fixed random seed for reproducibility.\n\n",
    ]

    # 1. Customers: 1,000 unique fictional email addresses.
    customers = []

    for customer_id in range(1, CUSTOMER_COUNT + 1):
        first = random.choice(FIRST_NAMES)
        last = random.choice(LAST_NAMES)

        name = f"{first} {last}"
        email = f"customer{customer_id:04d}@example.com"

        customers.append((
            customer_id,
            sql_text(name),
            sql_text(email),
        ))

    sql_parts.append(
        insert_statement(
            "customers",
            "customer_id, customer_name, customer_email",
            customers,
        )
    )

    # 2. Products: 20 products with fixed prices.
    products = []

    for product_id, (name, price_cents) in enumerate(PRODUCTS, start=1):
        products.append((
            product_id,
            sql_text(name),
            money(price_cents),
        ))

    sql_parts.append(
        insert_statement(
            "products",
            "product_id, name, price",
            products,
        )
    )

    # 3. Orders and order items.
    order_rows = []
    item_rows = []
    total_revenue_cents = 0
    completed_count = 0

    date_range_seconds = int((LAST_DATE - FIRST_DATE).total_seconds())

    for order_id in range(1, ORDER_COUNT + 1):
        customer_id = random.randint(1, CUSTOMER_COUNT)

        order_date = FIRST_DATE + timedelta(
            seconds=random.randint(0, date_range_seconds)
        )

        status = random.choices(
            STATUSES,
            weights=STATUS_WEIGHTS,
            k=1,
        )[0]

        # Each order contains 1–4 distinct products.
        item_count = random.randint(1, 4)
        product_ids = random.sample(
            range(1, PRODUCT_COUNT + 1),
            item_count,
        )

        order_total_cents = 0
        current_items = []

        for product_id in product_ids:
            unit_price_cents = PRODUCTS[product_id - 1][1]
            quantity = random.randint(1, 3)

            order_total_cents += unit_price_cents * quantity

            current_items.append((
                order_id,
                product_id,
                quantity,
                money(unit_price_cents),
            ))

        order_rows.append((
            order_id,
            customer_id,
            sql_text(status),
            money(order_total_cents),
            sql_text(order_date.strftime("%Y-%m-%d %H:%M:%S")),
        ))

        item_rows.extend(current_items)

        if status == "completed":
            completed_count += 1
            total_revenue_cents += order_total_cents

    # Insert orders before their dependent order_items.
    sql_parts.append(
        insert_statement(
            "orders",
            "order_id, customer_id, status, total_amount, order_date",
            order_rows,
        )
    )

    # Split item inserts into batches to keep SQL statements manageable.
    batch_size = 2_000

    for start in range(0, len(item_rows), batch_size):
        batch = item_rows[start:start + batch_size]

        sql_parts.append(
            insert_statement(
                "order_items",
                "order_id, product_id, quantity, unit_price",
                batch,
            )
        )

    # Write the output only after generation has finished.
    OUTPUT_FILE.write_text(
        "".join(sql_parts),
        encoding="utf-8",
    )

    print("Data generation completed.")
    print(f"Customers: {CUSTOMER_COUNT:,}")
    print(f"Products: {PRODUCT_COUNT:,}")
    print(f"Orders: {ORDER_COUNT:,}")
    print(f"Order items: {len(item_rows):,}")
    print(f"Completed orders: {completed_count:,}")
    print(
        "Completed-order revenue: "
        f"{money(total_revenue_cents)}"
    )
    print(f"SQL file: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
