# E-Commerce Order Intelligence Bot

A local AI-powered analytics assistant that lets an e-commerce store owner ask business questions in natural language and retrieve answers from order data.

## Project status

**Current stage:** Database setup and synthetic data generation complete.

## Tech stack

- **Python** — reproducible synthetic data generation
- **MySQL 8.4** — relational database
- **Docker** — local database environment
- **n8n** — workflow automation (integration planned)
- **Ollama** — local language model for natural-language-to-SQL (integration planned)
- **Telegram** — chat interface (integration planned)

## Repository structure

- `scripts/generate_data.py` — generates a large fictional e-commerce dataset
- `sql/schema.sql` — creates the normalized database schema
- `sql/sample_data.sql` — inserts a small sample dataset
- `docker-compose.yml` — defines the MySQL container

Generated SQL data is excluded from Git because it can be recreated using the Python script.

## Generate the large dataset

From the project root, run:

```powershell
& "C:\Python313\python.exe" .\scripts\generate_data.py
```

The script creates `sql/generated_data.sql` with fictional customers, products, orders, and order items. The generator uses a fixed random seed for reproducibility.

## Database design

The schema contains four tables:

- `customers` — customer details
- `products` — product catalogue and prices
- `orders` — order status, date, customer, and total
- `order_items` — products, quantities, and prices associated with each order

## Data privacy

The project uses fictional data and a local language model. Do not commit `.env` files, passwords, or other credentials.

## Planned capabilities

- Natural-language questions about sales and orders
- Read-only SQL execution with validation
- Telegram-based query interface
- Automated order-data ingestion
- Business analytics such as revenue trends and best-selling products