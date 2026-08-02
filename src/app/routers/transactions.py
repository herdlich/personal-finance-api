from fastapi import Depends, APIRouter
from sqlalchemy.orm import Session

from src.app.service import (
    create_transaction,
    list_transactions,
    get_transaction,
    delete_transaction,
)
from src.app.database import get_session

from src.app.schemas import (
    TransactionResponse,
    TransactionCreate,
    TransactionDeleteResponse,
)

router = APIRouter(prefix="/transactions", tags=["Transactions"])


@router.post("", response_model=TransactionResponse, summary="Create a transaction")
def create_transaction_endpoint(
    data: TransactionCreate,
    session: Session = Depends(get_session),
):
    return create_transaction(session=session, data=data)


@router.get(
    "", response_model=list[TransactionResponse], summary="Get a list of transactions"
)
def list_transactions_endpoint(session: Session = Depends(get_session)):
    return list_transactions(session=session)


@router.get(
    "/{transaction_id}",
    response_model=TransactionResponse,
    summary="Get a transaction by ID",
)
def get_transaction_endpoint(
    transaction_id: int, session: Session = Depends(get_session)
):
    return get_transaction(session=session, transaction_id=transaction_id)


@router.delete(
    "/{transaction_id}",
    response_model=TransactionDeleteResponse,
    summary="Delete a transaction by ID",
)
def delete_transaction_endpoint(
    transaction_id: int, session: Session = Depends(get_session)
):
    return delete_transaction(session=session, transaction_id=transaction_id)
