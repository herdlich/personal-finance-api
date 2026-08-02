from fastapi import FastAPI, HTTPException, status

from src.app.routers import reports, accounts, categories, transactions

app = FastAPI(
    title="Personal Finance API",
    description="API for a personal finance project",
    version="1.0.0",
)

app.include_router(reports.router)
app.include_router(accounts.router)
app.include_router(categories.router)
app.include_router(transactions.router)
