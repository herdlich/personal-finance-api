from fastapi import Depends, APIRouter
from sqlalchemy.orm import Session

from src.app.service import (
    create_account,
    get_account, 
    list_accounts
)

from src.app.database import get_session

from src.app.schemas import AccountCreate, AccountResponse

router = APIRouter(prefix="/accounts")


@router.post("", response_model=AccountResponse)
def create_account_endpoint(data: AccountCreate, session: Session = Depends(get_session)):
    return create_account(session=session, data=data)


@router.get("/{account_id}", response_model=AccountResponse)
def get_account_endpoint(account_id: int, session: Session = Depends(get_session)):
    return get_account(session=session, account_id=account_id)


@router.get("", response_model=list[AccountResponse])
def list_accounts_endpoint(session: Session = Depends(get_session)):
    return list_accounts(session=session)
