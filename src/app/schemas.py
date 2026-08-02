from pydantic import BaseModel, Field
from decimal import Decimal
from enum import Enum


class OperationType(str, Enum):
    INCOME = "income"
    EXPENSE = "expense"


class TransactionCreate(BaseModel):
    name: str
    amount: Decimal = Field(gt=0)
    operation_type: OperationType
    account_id: int
    category_id: int


class BalanceUpdate(BaseModel):
    account_id: int
    balance_update_type: OperationType
    amount: Decimal = Field(gt=0)
    