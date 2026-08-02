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


class CategoryCreate(BaseModel):
    name: str


class AccountCreate(BaseModel):
    name: str


class ReportSummaryResponse(BaseModel):
    total_income: Decimal
    total_expense: Decimal
    net_balance: Decimal
