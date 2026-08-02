from sqlalchemy.orm import Session
from sqlalchemy import select, desc, func

from decimal import Decimal

from src.app import models
from src.app.schemas import (
    OperationType,
    TransactionCreate,
    CategoryCreate,
    AccountCreate,
    ReportSummaryResponse,
)


def create_transaction(session: Session, data: TransactionCreate):
    try:
        account = session.get(models.Account, data.account_id)
        if not account:
            raise RuntimeError("Account ID not found")

        category = session.get(models.Category, data.category_id)
        if not category:
            raise RuntimeError("Category not found")

        if data.operation_type == OperationType.INCOME:
            new_balance = account.balance + data.amount
        elif data.operation_type == OperationType.EXPENSE:
            new_balance = account.balance - data.amount
        else:
            raise RuntimeError("Balance processing error")

        transaction = models.Transaction(
            name=data.name,
            amount=data.amount,
            operation_type=data.operation_type,
            account_id=data.account_id,
            category_id=data.category_id,
        )

        account.balance = new_balance

        session.add(transaction)

        session.commit()

        return transaction

    except Exception:
        session.rollback()
        raise


def create_category(session: Session, data: CategoryCreate):
    try:
        category = models.Category(name=data.name)

        session.add(category)
        session.commit()

        return category

    except Exception:
        session.rollback()
        raise


def create_account(session: Session, data: AccountCreate):
    try:
        account = models.Account(name=data.name)

        session.add(account)
        session.commit()

        return account

    except Exception:
        session.rollback()
        raise


def list_transactions(session: Session):
    statement = select(models.Transaction).order_by(
        desc(models.Transaction.transaction_id)
    )

    transactions = session.scalars(statement).all()

    return transactions


def list_categories(session: Session):
    statement = select(models.Category).order_by(models.Category.category_id)

    categories = session.scalars(statement).all()

    return categories


def list_accounts(session: Session):
    statement = select(models.Account).order_by(models.Account.account_id)

    accounts = session.scalars(statement).all()

    return accounts


def get_transaction(session: Session, transaction_id: int):
    transaction = session.get(models.Transaction, transaction_id)
    if not transaction:
        raise RuntimeError("Transaction not found")

    return transaction


def get_account(session: Session, account_id: int):
    account = session.get(models.Account, account_id)
    if not account:
        raise RuntimeError("Transaction not found")

    return account


def delete_transaction(session: Session, transaction_id: int):
    try:
        transaction = session.get(models.Transaction, transaction_id)
        if not transaction:
            raise RuntimeError("Transaction ID not found")

        account = session.get(models.Account, transaction.account_id)
        if not account:
            raise RuntimeError("Account of transaction not found")

        if transaction.operation_type == OperationType.INCOME:
            updated_balance = account.balance - transaction.amount
        elif transaction.operation_type == OperationType.EXPENSE:
            updated_balance = account.balance + transaction.amount
        else:
            raise RuntimeError("Balance processing error")

        account.balance = updated_balance

        session.delete(transaction)

        session.commit()

        return {
            "transaction_id": transaction_id,
            "status": "deleted",
        }

    except Exception:
        session.rollback()
        raise


def get_summary_report(session: Session):
    statement_income = select(func.sum(models.Transaction.amount)).where(
        models.Transaction.operation_type == OperationType.INCOME
    )

    total_income = session.scalar(statement_income)
    if total_income is None:
        total_income = Decimal("0.00")

    statement_expense = select(func.sum(models.Transaction.amount)).where(
        models.Transaction.operation_type == OperationType.EXPENSE
    )

    total_expense = session.scalar(statement_expense)
    if total_expense is None:
        total_expense = Decimal("0.00")

    net_balance = total_income - total_expense

    summary_report = {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_balance": net_balance,
    }

    return summary_report
