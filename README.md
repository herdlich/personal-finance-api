# Personal Finance API

A FastAPI-based REST API for managing personal finances with PostgreSQL.

The service allows users to create financial accounts and categories, record income and expenses, automatically update account balances, retrieve transactions, delete transactions with balance reversal, and generate a financial summary report.

## Features

- Create financial accounts
- Create transaction categories
- Record income and expense transactions
- Automatically update account balances
- Validate positive transaction amounts
- Restrict transaction types to `income` and `expense`
- List accounts, categories, and transactions
- Retrieve accounts and transactions by ID
- Delete transactions and automatically reverse their balance effect
- Generate income, expense, and net-balance summaries
- PostgreSQL persistence through SQLAlchemy 2
- Alembic database migrations
- Interactive OpenAPI documentation
- Automated service, API, database, and migration tests
- Isolated PostgreSQL databases for application tests and migration tests

## Technology Stack

- Python 3.10+
- FastAPI
- Pydantic
- SQLAlchemy 2
- PostgreSQL
- Psycopg
- Alembic
- Uvicorn
- Pytest
- HTTPX2

## Project Structure

```text
personal_finance_api/
├── 📁 alembic/
│   ├── 📁 versions/                    # Alembic migration revisions
│   └── ⚙️ env.py                       # Alembic environment configuration
├── 📁 src/
│   └── 📁 app/
│       ├── 📁 routers/
│       │   ├── 📄 __init__.py
│       │   ├── 📄 accounts.py          # Account API endpoints
│       │   ├── 📄 categories.py        # Category API endpoints
│       │   ├── 📄 reports.py           # Financial report endpoints
│       │   └── 📄 transactions.py      # Transaction API endpoints
│       ├── 📄 api.py                   # FastAPI application and router registration
│       ├── 📄 database.py              # SQLAlchemy engine, session factory, and Base
│       ├── 📄 models.py                # SQLAlchemy ORM models
│       ├── 📄 schemas.py               # Pydantic request/response schemas
│       └── 📄 service.py               # Business logic and database operations
├── 📁 tests/
│   ├── 📁 api/
│   │   ├── 🧪 test_accounts.py
│   │   ├── 🧪 test_categories.py
│   │   ├── 🧪 test_reports.py
│   │   └── 🧪 test_transactions.py
│   ├── 📁 integration/
│   │   ├── 🧪 test_database.py        # PostgreSQL commit and rollback tests
│   │   └── 🧪 test_migrations.py      # Alembic upgrade tests
│   ├── ⚙️ conftest.py                 # Shared PostgreSQL and TestClient fixtures
│   └── 🧪 test_services.py            # Service-layer happy-path tests
├── ⚙️ .env.example                    # Environment variable template
├── ⚙️ alembic.ini                     # Alembic configuration
├── 📄 requirements.txt                # Python dependencies
└── 📘 README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/herdlich/personal-finance-api.git
cd personal-finance-api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

Activate it on Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## PostgreSQL Setup

Create three PostgreSQL databases:

```text
finance_db
finance_test_db
finance_migration_test_db
```

They are used for different purposes:

```text
finance_db                 → development API
finance_test_db            → service, API, and database tests
finance_migration_test_db  → isolated Alembic migration tests
```

Create a `.env` file in the project root based on `.env.example`:

```env
DATABASE_URL=postgresql+psycopg://postgres:password@localhost:5432/finance_db
DATABASE_TEST_URL=postgresql+psycopg://postgres:password@localhost:5432/finance_test_db
DATABASE_MIGRATION_TEST_URL=postgresql+psycopg://postgres:password@localhost:5432/finance_migration_test_db
```

Replace `postgres`, `password`, host, port, or database names if your PostgreSQL configuration is different.

Do not commit `.env` to version control.

## Database Migrations

Apply all migrations to the development database:

```bash
alembic upgrade head
```

Check the current migration revision:

```bash
alembic current
```

Apply migrations to the regular test database:

```bash
alembic -x db=test upgrade head
```

Alembic supports separate database modes through `-x db=...`:

```text
default        → DATABASE_URL
db=test        → DATABASE_TEST_URL
db=migration   → DATABASE_MIGRATION_TEST_URL
```

The migration test suite uses the dedicated migration database and returns it to Alembic `base` after the test.

## Running the API

Run the command from the project root:

```bash
uvicorn src.app.api:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive documentation:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

### Accounts

| Method | Endpoint                 | Description              |
| ------ | ------------------------ | ------------------------ |
| `POST` | `/accounts`              | Create an account        |
| `GET`  | `/accounts`              | Get all accounts         |
| `GET`  | `/accounts/{account_id}` | Get one account by ID    |

### Categories

| Method | Endpoint       | Description          |
| ------ | -------------- | -------------------- |
| `POST` | `/categories`  | Create a category    |
| `GET`  | `/categories`  | Get all categories   |

### Transactions

| Method   | Endpoint                         | Description                              |
| -------- | -------------------------------- | ---------------------------------------- |
| `POST`   | `/transactions`                  | Create an income or expense transaction  |
| `GET`    | `/transactions`                  | Get all transactions                     |
| `GET`    | `/transactions/{transaction_id}` | Get one transaction by ID                |
| `DELETE` | `/transactions/{transaction_id}` | Delete a transaction and reverse balance |

### Reports

| Method | Endpoint           | Description                                  |
| ------ | ------------------ | -------------------------------------------- |
| `GET`  | `/reports/summary` | Get total income, expense, and net balance   |

## Usage Examples

### Create an account

```http
POST /accounts
Content-Type: application/json
```

```json
{
  "name": "Main account"
}
```

Example response:

```json
{
  "account_id": 1,
  "name": "Main account",
  "balance": "0.00",
  "created_at": "2026-08-07T12:00:00"
}
```

The initial account balance is `0.00`.

### Create a category

```http
POST /categories
Content-Type: application/json
```

```json
{
  "name": "Salary"
}
```

Example response:

```json
{
  "category_id": 1,
  "name": "Salary"
}
```

Category names are unique.

### Create an income transaction

```http
POST /transactions
Content-Type: application/json
```

```json
{
  "name": "August salary",
  "amount": "2500.00",
  "operation_type": "income",
  "account_id": 1,
  "category_id": 1
}
```

Example response:

```json
{
  "transaction_id": 1,
  "name": "August salary",
  "amount": "2500.00",
  "operation_type": "income",
  "account_id": 1,
  "category_id": 1,
  "created_at": "2026-08-07T12:05:00"
}
```

Creating an income transaction increases the related account balance:

```text
0.00 + 2500.00 = 2500.00
```

### Create an expense transaction

```http
POST /transactions
Content-Type: application/json
```

```json
{
  "name": "Groceries",
  "amount": "150.00",
  "operation_type": "expense",
  "account_id": 1,
  "category_id": 2
}
```

Creating an expense transaction decreases the related account balance:

```text
2500.00 - 150.00 = 2350.00
```

Transaction amounts must be greater than zero. The supported operation types are:

```text
income
expense
```

### Get all accounts

```http
GET /accounts
```

Example response:

```json
[
  {
    "account_id": 1,
    "name": "Main account",
    "balance": "2350.00",
    "created_at": "2026-08-07T12:00:00"
  }
]
```

### Get all transactions

```http
GET /transactions
```

Transactions are returned in descending `transaction_id` order, so newer transactions appear first.

Example response:

```json
[
  {
    "transaction_id": 2,
    "name": "Groceries",
    "amount": "150.00",
    "operation_type": "expense",
    "account_id": 1,
    "category_id": 2,
    "created_at": "2026-08-07T12:10:00"
  },
  {
    "transaction_id": 1,
    "name": "August salary",
    "amount": "2500.00",
    "operation_type": "income",
    "account_id": 1,
    "category_id": 1,
    "created_at": "2026-08-07T12:05:00"
  }
]
```

### Get one account

```http
GET /accounts/1
```

The endpoint returns the account matching the requested primary key.

### Get one transaction

```http
GET /transactions/1
```

The endpoint returns the transaction matching the requested primary key.

### Delete a transaction

```http
DELETE /transactions/2
```

Example response:

```json
{
  "transaction_id": 2,
  "status": "deleted"
}
```

Deleting a transaction also reverses its effect on the related account balance.

For example, deleting an expense of `150.00` changes the balance from:

```text
2350.00 → 2500.00
```

Deleting an income transaction performs the opposite adjustment.

### Get the summary report

```http
GET /reports/summary
```

Example response:

```json
{
  "total_income": "2500.00",
  "total_expense": "150.00",
  "net_balance": "2350.00"
}
```

The report calculates:

```text
net_balance = total_income - total_expense
```

If there are no transactions, all summary values are `0.00`.

## How It Works

### Creating a transaction

```text
Transaction request
→ Pydantic validation
→ load account
→ load category
→ calculate new account balance
→ create transaction
→ update account balance
→ commit both changes in one database transaction
→ API response
```

Income:

```text
new_balance = current_balance + amount
```

Expense:

```text
new_balance = current_balance - amount
```

The transaction record and account balance update are committed together. If the operation fails before the commit completes, the service rolls back the database transaction.

### Deleting a transaction

```text
Transaction ID
→ load transaction
→ load related account
→ reverse transaction effect
→ delete transaction
→ commit balance change and deletion together
→ API response
```

Deleting an income subtracts its amount from the account balance. Deleting an expense adds its amount back.

### Summary report

```text
transactions
→ sum all income
→ sum all expenses
→ calculate income - expense
→ return summary
```

## Database

The application uses three main PostgreSQL tables.

### `accounts`

Stores financial accounts:

- `account_id` — primary key
- `name` — account name
- `balance` — current balance stored as `NUMERIC(12, 2)`
- `created_at` — creation timestamp

New accounts start with a zero balance.

### `categories`

Stores transaction categories:

- `category_id` — primary key
- `name` — unique category name

### `transactions`

Stores income and expense records:

- `transaction_id` — primary key
- `name` — transaction description
- `amount` — positive amount stored as `NUMERIC(12, 2)`
- `operation_type` — `income` or `expense`
- `account_id` — foreign key to `accounts`
- `category_id` — foreign key to `categories`
- `created_at` — creation timestamp

Database-level constraints enforce:

- `amount > 0`
- `operation_type IN ('income', 'expense')`
- valid account foreign keys
- valid category foreign keys

Account balances are changed through transaction operations rather than arbitrary balance updates.

## Architecture

The project uses a compact layered structure:

```text
HTTP request
→ FastAPI router
→ service layer
→ SQLAlchemy Session
→ PostgreSQL
```

Responsibilities are separated as follows:

- **Routers** handle HTTP requests, dependency injection, and response models.
- **Schemas** validate request data and serialize responses.
- **Services** contain business logic and transaction handling.
- **Models** define the SQLAlchemy ORM mapping.
- **Database configuration** provides the engine, session factory, declarative base, and FastAPI session dependency.
- **Alembic** manages database schema changes.

The project intentionally does not use a repository layer; services work directly with SQLAlchemy `Session` objects.

## Testing

The project uses isolated PostgreSQL databases for automated tests.

Before running the full test suite, make sure the regular test database has the current schema:

```bash
alembic -x db=test upgrade head
```

Run all tests from the project root:

```bash
pytest
```

Verbose output:

```bash
pytest -v
```

The current test suite covers:

- account, category, and transaction creation
- account balance updates for transactions
- account, category, and transaction list operations
- list ordering
- account and transaction retrieval by ID
- transaction deletion
- balance reversal after transaction deletion
- summary-report calculations
- FastAPI account, category, transaction, and report endpoints
- PostgreSQL persistence after `commit()`
- PostgreSQL rollback behavior
- Alembic `upgrade head` on an isolated migration database
- automatic cleanup of test data between tests

API tests replace the application's normal `get_session` dependency with a test PostgreSQL session through FastAPI dependency overrides.

Migration tests use `finance_migration_test_db`, independently of the database used by service and API tests.

## Current Limitations

- There is no authentication or user-account system.
- Accounts cannot be transferred between each other.
- Account balances cannot be updated directly through the API.
- Transactions currently support only `income` and `expense`.
- There are no recurring transactions.
- There is no transaction filtering, pagination, or date-range reporting.
- The report currently provides only total income, total expense, and net balance.
- Negative-balance behavior is not explicitly restricted by the current business rules.
- Error-path and negative test coverage is planned as a follow-up improvement.
- There is no Docker or deployment configuration.

## Possible Future Improvements

- Expanded negative and error-path test coverage
- Consistent domain exceptions and HTTP error responses
- Transaction filtering by account, category, operation type, and date
- Pagination
- Date-range and category-based reports
- Account-to-account transfers
- Configurable negative-balance rules
- Recurring transactions
- Authentication and per-user financial data
- Docker and Docker Compose support
- CI pipeline for migrations and tests
- Deployment configuration

## License

No license has been specified yet.
