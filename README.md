# Personal Finance API
Personal Finance API is a backend project for managing personal finances. The planned API will allow users to create financial accounts and categories, record income and expenses, automatically update account balances, and retrieve transaction summaries.

The project is currently in the initial development stage. It is intended as a practical study of FastAPI, PostgreSQL, SQLAlchemy, Alembic, database transactions, and layered backend architecture.

## Roadmap
- [x] **_PostgreSQL_**;
- [x] **_SQLAlchemy_**;
- [x] **_Alembic_**;
- [x] **_Add account model:_** account_id, name, balance, created_at;
- [x] **_Add transaction model:_** transaction_id, name, amount, operation_type, account_id, category_id, created_at;
- [x] **_Business-logic:_** cash inflow / outflow;
- [x] **_Pydantic-responses and FastAPI_**;
- [x] **_Delete transaction_**;
- [x] **_Filters and report_**;
- [ ] **_Tests:_** models, database, service, api.

## Planned Project Structure
```text
personal_finance_api/
├── 📁 src/
│    └── 📁 app/
│         ├── 📄 api.py
│         ├── ⚙️ database.py
│         ├── 📄 models.py
│         ├── 📄 schemas.py
│         ├── 📄 services.py
│         └── 📁 routers/
│              ├── 📄 __init__.py
│              ├── 📄 categories.py
│              ├── 📄 accounts.py
│              ├── 📄 transactions.py
│              └── 📄 reports.py
├── 📁 tests/
│    ├── ⚙️ conftest.py
│    ├── 🧪 test_models.py
│    ├── 🧪 test_services.py
│    ├── 📁 api/
│    │   ├── 🧪 test_categories.py
│    │   ├── 🧪 test_accounts.py
│    │   ├── 🧪 test_transactions.py
│    │   └── 🧪 test_reports.py
│    └── 📁 integration/
│        ├── 🧪 test_database.py
│        └── 🧪 test_migrations.py
├── 📁 alembic/
│    ├── 📁 versions/
│    ├── ⚙️ env.py
│    ├── 📄 README
│    └── 🧩 script.py.mako
├── 📦 requirements.txt
├── 🔐 .env.example
└── 📘 README.md
```
