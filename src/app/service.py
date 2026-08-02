from sqlalchemy.orm import Session

from src.app import models
from src.app.schemas import TransactionCreate, BalanceUpdate, OperationType


def create_transaction(session: Session, data: TransactionCreate):
    try:
        account = session.get(models.Account, data.account_id)
        if not account:
            raise RuntimeError("Account ID not found")

        category = session.get(models.Category, data.category_id)
        if not category:
            raise RuntimeError("Category not found")

        if data.operation_type == "income":
            new_balance = account.balance + data.amount
        elif data.operation_type == "expense":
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


def update_balance(session: Session, data: BalanceUpdate):
    try:
        account = session.get(models.Account, data.account_id)
        if not account:
            raise RuntimeError("Account ID not found")

        if data.balance_update_type == OperationType.INCOME:
            updated_balance = account.balance + data.amount
        elif data.balance_update_type == OperationType.EXPENSE:
            updated_balance = account.balance - data.amount
        else:
            raise RuntimeError("Balance processing error")

        account.balance = updated_balance

        session.commit()

        return {"updated_balance": updated_balance}

    except Exception:
        session.rollback()
        raise
    