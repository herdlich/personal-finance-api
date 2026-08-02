from sqlalchemy import ForeignKey, Numeric, func, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from decimal import Decimal

from src.app.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    __table_args__ = (
        CheckConstraint(
            "amount > 0",
            name="ck_transactions_amount_positive"
        ),
        CheckConstraint(
            "operation_type IN ('income', 'expense')",
            name="ck_transactions_operation_type"
        )
    )

    transaction_id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str]

    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2))

    operation_type: Mapped[str]

    account_id: Mapped[int] = mapped_column(ForeignKey("accounts.account_id"))

    category_id: Mapped[int] = mapped_column(ForeignKey("categories.category_id"))

    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class Category(Base):
    __tablename__ = "categories"

    category_id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(unique=True)


class Account(Base):
    __tablename__ = "accounts"

    account_id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str]

    balance: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
        default=Decimal("0.00"),
        server_default="0.00",
    )

    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
