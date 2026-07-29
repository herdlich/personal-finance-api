from sqlalchemy import ForeignKey, Numeric, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import datetime
from decimal import Decimal


class Base(DeclarativeBase):
    pass


class Transaction(Base):
    __tablename__ = "transactions"

    transaction_id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str]

    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2))

    operation_type: Mapped[str]

    account_id: Mapped[int] = mapped_column(
        ForeignKey("accounts.account_id")
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.category_id")
    )

    created_at: Mapped[datetime] = mapped_column(server_default=func.now())


class Categories(Base):
    __tablename__ = "categories"

    category_id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(unique=True)


class Accounts(Base):
    __tablename__ = "accounts"

    account_id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str]

    balance: Mapped[Decimal] = mapped_column(Numeric(12, 2))

    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
