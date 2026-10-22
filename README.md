<div align="center">

<img src="screenshots/E-Commerce_Order_Intelligence_Bot_Cover.png.png" alt="E-Commerce Order Intelligence Bot project cover" width="100%">

# E-Commerce Order Intelligence Bot

**Ask questions in natural language. Get insights from your e-commerce data.**

A Telegram-based analytics assistant that turns business questions into SQL queries and returns database-backed answers using a locally hosted language model, Python-based query validation, MySQL, and n8n.

**Status:** Functional portfolio prototype

</div>

## Project Demo

### Workflow Architecture

The n8n workflow connects Telegram, an Ollama-powered language model, Python-based SQL validation, MySQL query execution, and response formatting.

<div align="center">
<img src="screenshots/n8n_workflow.png.png" alt="n8n workflow for the E-Commerce Order Intelligence Bot" width="100%">
</div>

### Telegram Conversation

Ask questions about orders and product performance and receive answers based on the project's database.

<div align="center">
<img src="screenshots/telegram_chat.png" alt="Telegram conversation with the E-Commerce Order Intelligence Bot" width="78%">
</div>

## Features

- Ask e-commerce business questions through Telegram.
- Generate MySQL queries with Ollama and Qwen2.5 7B.
- Validate generated SQL before execution.
- Query a normalized e-commerce database.
- Return formatted results through Telegram.
- Check answers against known database metrics.
- Return a predefined response for questions outside the database's scope.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | SQL validation, result formatting, and data generation |
| MySQL | Relational storage and analytics |
| n8n | Workflow orchestration |
| Ollama + Qwen2.5 7B | Locally hosted SQL generation |
| Telegram Bot API | Chat interface |
| Docker | Containerized services |
| Cloudflare Quick Tunnel | Temporary HTTPS endpoint for Telegram webhooks |
| Git | Version control |

## How It Works

```text
Telegram message
       |
       v
Telegram Trigger (n8n)
       |
       v
Basic LLM Chain + Ollama
       |
       v
Python SQL Validator
       |
       v
MySQL Query Execution
       |
       v
Python Result Formatter
       |
       v
Telegram Send Message
```

The language model generates a query using the supplied schema and business rules. A Python validator checks the query before it is sent to MySQL. The result is formatted and returned to the originating Telegram chat.

## Database and Dataset

The analytical database contains four tables:

- `customers`: customer identifiers, names, email addresses, and creation timestamps.
- `products`: product identifiers, names, prices, and creation timestamps.
- `orders`: order identifiers, customer references, statuses, totals, and dates.
- `order_items`: order references, product references, quantities, and recorded unit prices.

The demonstration dataset is synthetic.

| Dataset component | Records |
|---|---:|
| Customers | 1,000 |
| Products | 20 |
| Orders | 10,000 |
| Order items | 25,209 |

### Verified Dataset Metrics

| Metric | Result |
|---|---:|
| Total orders | 10,000 |
| Completed orders | 7,550 |
| Completed-order revenue | 54,846,493.00 |

The dataset does not specify a currency, so revenue is shown without a currency symbol. These figures describe synthetic demonstration data, not a real business.

## Business Rules

The LLM prompt instructs the model to:

- Generate one MySQL `SELECT` statement.
- Use only the documented tables and columns.
- Use explicit joins.
- Calculate revenue and customer spending using completed orders.
- Filter product-sales calculations to completed orders.
- Return the top five products or customers by default for ranked questions.
- Return a predefined response for questions unrelated to the database.
- Distinguish total orders from completed orders.

**Total orders** should count all rows in `orders`; **completed orders** should filter on `status = 'completed'`.

## SQL Safety and Validation

The workflow uses three layers of protection:

1. **Prompt restrictions** guide the language model toward permitted, read-only queries.
2. **Python validation** checks for empty output, non-`SELECT` statements, comments, extra statements, selected disallowed keywords, and unapproved table names.
3. **Database permissions** provide an additional safeguard: the application account is intended to have only `SELECT` access to the analytical database.

The validator is a lightweight text-based filter, not a complete SQL parser. It does not guarantee that every unsafe or incorrect query will be rejected. Database permissions are an important independent safeguard.

Tested scenarios include an obvious non-`SELECT` query, an unapproved table, multiple SQL statements, an unsupported question, and a query returning no rows. These checks are baseline tests, not exhaustive security testing.

## Example Questions and Results

| Example question | Verified or expected result |
|---|---|
| How many orders are there in total? | 10,000 |
| How many orders are completed? | 7,550 |
| Which are the top five products by revenue? | Five ranked products |
| What is the capital of Japan? | Unsupported-question response |

Observed top-five product results:

| Product | Revenue | Units sold |
|---|---:|---:|
| Portable SSD | 9,433,113.00 | 1,887 |
| USB Microphone | 5,096,979.00 | 1,821 |
| Mechanical Keyboard | 4,730,607.00 | 1,893 |
| Headphones | 4,222,080.00 | 1,920 |
| Laptop Backpack | 3,950,024.00 | 1,976 |

Revenue is based on completed-order items. The currency is unspecified.

## Prerequisites

These instructions assume you are using the existing local environment. They are not intended to create a new database, reset data, or rebuild your setup from scratch.

You will need:

- Docker Desktop with working WSL integration.
- The existing n8n and MySQL containers.
- Ollama with the `qwen2.5:7b` model available.
- A Telegram bot and its credential configured in n8n.
- Cloudflare `cloudflared`.
- The existing database and demonstration dataset.

Keep credentials in n8n's credential store or local environment configuration. Never commit bot tokens, database passwords, API keys, or private `.env` files.

## Start the Project

### 1. Start Docker Desktop

Open Docker Desktop and wait until its engine is running.

### 2. Start n8n

Open WSL Ubuntu and navigate to the directory containing your existing Compose file. For the usual `~/n8n` location:

```bash
cd ~/n8n
docker compose -f compose.yml up -d
```

If your Compose file is stored elsewhere, use that directory instead.

Check running containers:

```bash
docker ps
```

If MySQL is a separately managed existing container and is stopped, start it without recreating it:

```bash
docker start ecommerce-mysql
```

From Windows PowerShell, check the n8n health endpoint:

```powershell
Invoke-WebRequest http://127.0.0.1:5678/healthz -UseBasicParsing
```

A healthy instance should return HTTP 200 with a status indicating that the service is healthy.

**Do not run `docker compose down -v` or remove Docker volumes.** Those actions can delete persistent application data.

### 3. Verify Ollama

In Windows PowerShell, run:

```powershell
ollama list
```

Confirm that `qwen2.5:7b` appears in the model list.

If Ollama is not running, start it using your installed Ollama application. If you normally run the server manually, use a separate terminal:

```powershell
ollama serve
```

Do not start a second server if Ollama is already running.

### 4. Start Cloudflare Quick Tunnel

In a separate PowerShell window, run:

```powershell
cloudflared tunnel --url http://127.0.0.1:5678
```

Keep this terminal open while using the Telegram bot. The Quick Tunnel provides a temporary public HTTPS endpoint so Telegram can reach your local n8n instance.

If `cloudflared` is not on your `PATH`, run it using its installed executable path.

### 5. Check the Webhook Configuration

Cloudflare Quick Tunnel generates a temporary hostname. If it changes, verify and update n8n's public webhook URL configuration as needed, restart n8n if the configuration change requires it, and confirm that Telegram is using the current webhook.

Do not publish a temporary tunnel hostname as a permanent project endpoint.

### 6. Run the Telegram Workflow

1. Open n8n at `http://127.0.0.1:5678`.
2. Confirm that **E-Commerce Order Intelligence Bot** is published and active.
3. Confirm that the Telegram credentials are configured.
4. Send a question to your Telegram bot.
5. Check the n8n execution history if the bot does not respond.

For normal demonstrations, keep the workflow published. To use the Telegram Trigger's test listener, unpublish the workflow first; test listening and production webhook listening cannot operate simultaneously for the same trigger.

## Troubleshooting

### Telegram does not reply

- Inspect the latest n8n execution and identify the first failed node.
- Check the Telegram credential, workflow status, and current webhook URL.
- Confirm that the local n8n health endpoint responds.
- Make sure the Cloudflare Quick Tunnel is still running.

### The LLM reports that no prompt was specified

Telegram message text is supplied in `message.text`. The workflow prompt expression supports both Telegram and n8n chat-input formats:

```javascript
{{ $json.chatInput || $json.message?.text || '' }}
```

### Cloudflare reports “connection refused”

- Check the local n8n health endpoint.
- Check container status and port mapping.
- Review the tunnel terminal output.
- Verify that the tunnel points to the correct local n8n port.

### Total orders incorrectly returns 7,550

Inspect the generated SQL. Total orders should use `COUNT(*)` without a status filter. Completed orders should filter on `status = 'completed'`. Refine the prompt and retest both questions if necessary.

### The workflow works in test mode but not in production

Confirm that the workflow is published, the webhook URL is current, and another workflow is not competing for the same Telegram bot webhook.

## Repository Structure

```text
ecommerce-order-intelligence-bot/
├── README.md
├── .gitignore
├── docker-compose.yml
├── screenshots/
│   ├── E-Commerce_Order_Intelligence_Bot_Cover.png
│   ├── n8n_workflow.png
│   └── telegram_chat.png
├── scripts/
│   └── generate_data.py
├── sql/
│   ├── schema.sql
│   └── sample_data.sql
└── n8n/
    ├── E-Commerce Order Intelligence Bot.json
    └── E-Commerce Order Intelligence Bot - Working Baseline.json
```

Check that this tree matches the files actually in your repository. Keep `.env` and other secret configuration files local and ensure they are ignored by Git. Review workflow exports for embedded secrets before publishing.

The final workflow export represents the Telegram-based implementation. The working baseline is retained as a recovery reference. Avoid activating competing Telegram Trigger workflows that use the same bot.

## Limitations

- SQL validation is text-based and incomplete.
- Language-model-generated SQL can be incorrect or inconsistent with the intended metric.
- The dataset is synthetic and has no specified currency.
- Cloudflare Quick Tunnel is temporary and depends on local connectivity.
- The workflow depends on n8n, MySQL, Ollama, and the tunnel being available.
- User authorization, query timeouts, result-size limits, and exhaustive security testing need further work.

## Future Improvements

- Use a MySQL-aware SQL parser and validate query structures.
- Add query timeouts and result-size limits.
- Expand automated and adversarial tests.
- Improve date-based analytics and clarify ambiguous metrics.
- Improve error handling and response formatting.
- Add a short demonstration video.

## Project Summary

This project demonstrates a Telegram-based e-commerce analytics assistant built with n8n, Ollama, Qwen2.5 7B, Python, and MySQL. It brings together relational analytics, natural-language-to-SQL generation, workflow automation, query validation, and result verification.

A key lesson is that a query executing successfully does not guarantee a correct business answer. Generated SQL must be checked against the intended metric and verified against the underlying data.
