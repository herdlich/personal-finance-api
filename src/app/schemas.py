from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal
from enum import Enum
from datetime import datetime


class FinanceBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)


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


class TransactionResponse(FinanceBase):
    transaction_id: int
    name: str
    amount: Decimal
    operation_type: OperationType
    account_id: int
    category_id: int
    created_at: datetime


class TransactionDeleteResponse(BaseModel):
    transaction_id: int
    status: str


class CategoryResponse(FinanceBase):
    category_id: int
    name: str


class AccountResponse(FinanceBase):
    account_id: int
    name: str
    balance: Decimal
    created_at: datetime
