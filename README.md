# E-Commerce Order Intelligence Bot

An AI-powered analytics assistant that lets e-commerce store owners ask questions about their orders in plain English and receive answers directly from their data.

Instead of manually exporting spreadsheets or writing SQL queries, a store owner can ask questions such as:

- How many orders do we have?
- What is the total revenue from completed orders?
- Which products generate the most revenue?
- Which customers have spent the most?

The project combines a relational database, a locally running language model, and workflow automation to make business data easier to query.

## Project Status

**Current stage: Working local analytics prototype**

The core natural-language analytics workflow is operational. Users can submit questions through the n8n chat interface, have Ollama generate SQL, query MySQL, and receive formatted results.

### What's working

- Synthetic e-commerce data generation using Python
- Normalized MySQL database schema
- Local MySQL environment running in Docker
- n8n connected to MySQL
- Ollama running locally with the `qwen2.5:7b` model
- Natural-language questions translated into SQL
- Basic SQL validation before query execution
- Query results formatted into readable chat responses

Telegram integration and automated ingestion of live e-commerce orders are future enhancements.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Generate reproducible synthetic data |
| MySQL 8.4 | Store and query e-commerce data |
| Docker | Run the local database environment |
| n8n | Orchestrate the analytics workflow |
| Ollama | Run the local language model |
| Qwen2.5 7B | Translate natural-language questions into SQL |
| Telegram | Planned messaging interface |

## How It Works

The current prototype follows this workflow:

1. **Ask a question:** The user submits a business question through n8n chat.
2. **Generate SQL:** Ollama converts the question into a MySQL query.
3. **Validate the query:** A Python node applies basic SQL validation checks.
4. **Query the database:** n8n executes the query against MySQL.
5. **Format the results:** A Python node converts the returned rows into a readable response.
6. **Return the answer:** The user receives the results in chat.

The language model and database run locally, while n8n coordinates the workflow.

## Example Analytics Results

The prototype has been tested against a synthetic dataset containing:

- 1,000 customers
- 20 products
- 10,000 orders
- 25,209 order items

Example questions and validated results include:

| Business question | Result |
|---|---:|
| How many orders are there in total? | 10,000 |
| What is the total revenue from completed orders? | 54,846,493.00 |
| Which five products generate the most revenue? | Returns a ranked list of five products |
| Which five customers have spent the most? | Returns a ranked list of five customers |

The dataset is fictional and generated for demonstration purposes. Revenue values are shown in dataset units; no currency has been assigned.

## Database Design

The database uses a normalized relational schema with four tables.

| Table | Description |
|---|---|
| `customers` | Customer names, email addresses, and creation dates |
| `products` | Product catalogue and prices |
| `orders` | Customer references, order statuses, dates, and order totals |
| `order_items` | Products purchased, quantities, and item-level prices |

Foreign keys connect customers to orders and orders to their associated order items. Product references connect order items to the product catalogue.

This structure supports queries for revenue, order volume, product performance, and customer spending.

## Repository Structure

```text
ecommerce-order-intelligence-bot/
├── scripts/
│   └── generate_data.py
├── sql/
│   ├── schema.sql
│   └── sample_data.sql
├── n8n/
│   └── ecommerce-order-intelligence-bot.json
├── docker-compose.yml
├── .gitignore
└── README.md
```

The `n8n/` directory contains an exported workflow backup if you have saved it there.

The generated dataset, `sql/generated_data.sql`, is excluded from Git because it can be recreated using the Python generator.

## Getting Started

### Prerequisites

- Python installed on your machine
- Docker Desktop
- MySQL 8.4-compatible environment
- n8n
- Ollama with the `qwen2.5:7b` model

### 1. Clone or download the repository

Open a terminal in the project directory.

### 2. Generate the synthetic dataset

Run the following command in PowerShell from the project root:

```powershell
& "C:\Python313\python.exe" .\scripts\generate_data.py
```

This creates `sql/generated_data.sql` with reproducible fictional customers, products, orders, and order items.

The script uses a fixed random seed so the dataset can be regenerated consistently.

**Note:** The command above uses the Python installation path from the development environment. Update it if Python is installed elsewhere on your machine.

### 3. Set up the database

Configure the local environment variables in your private `.env` file and start the project's MySQL service using Docker Compose.

Use the supplied SQL schema and generated data to initialize the appropriate project database. Follow the database configuration in `docker-compose.yml`.

Do not commit passwords or other secrets.

### 4. Configure the AI workflow

Start Ollama and ensure the `qwen2.5:7b` model is available. Configure n8n to connect to Ollama and the MySQL analytics database.

Import the exported workflow JSON if you want to restore the saved workflow, then verify its credentials in your own environment.

### 5. Test the assistant

Try questions such as:

- `How many orders are there in total?`
- `What is the total revenue from completed orders?`
- `Show the top 5 products by revenue from completed orders.`
- `Which 5 customers have spent the most on completed orders?`

Exact results depend on the dataset loaded into the database.

## SQL Safety and Limitations

The prototype includes basic SQL validation and tests for several unsafe input patterns, including destructive statements, unapproved table names, and multiple statements.

These checks are not a complete SQL security solution. Text-based validation can miss more complex SQL syntax and bypasses.

The database account used by the analytics workflow should have **read-only permissions**, restricted to the intended analytics database. Do not expose the workflow to untrusted users without additional security controls, query restrictions, and testing.

## Data Privacy

- The project uses fictional, synthetic e-commerce data.
- Ollama runs locally in the development environment.
- Database credentials and environment variables must remain private.
- Never commit `.env` files, passwords, API tokens, or credential exports to GitHub.
- Review exported n8n workflow JSON files before publishing them.

## Roadmap

- [x] Create a normalized MySQL schema
- [x] Generate a reproducible synthetic dataset
- [x] Run MySQL locally using Docker
- [x] Connect n8n to MySQL
- [x] Connect Ollama for natural-language-to-SQL generation
- [x] Return formatted analytics results through chat
- [x] Test basic SQL validation rules
- [ ] Strengthen SQL validation and expand automated tests
- [ ] Improve error handling and unsupported-question responses
- [ ] Connect a Telegram bot
- [ ] Automate order ingestion from an e-commerce source
- [ ] Publish a documented GitHub portfolio release

## Future Enhancements

Potential extensions include:

- Sales and revenue trends over time
- Best-selling products and customer segmentation
- Date-range and order-status filters
- Integration with WooCommerce or another e-commerce platform
- Scheduled business summaries
- More comprehensive query validation and logging

## Project Goal

The goal is to demonstrate how data analytics, SQL, local language models, and workflow automation can work together to make operational business data easier to access.

The project also serves as a foundation for exploring data engineering concepts such as data ingestion, database design, workflow orchestration, and reproducible data pipelines.
