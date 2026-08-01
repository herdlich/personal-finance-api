from pydantic import BaseModel
from decimal import Decimal


class TransactionCreate(BaseModel):
    name: str
    amount: Decimal
    operation_type: str
    account_id: int
    category_id: int
    