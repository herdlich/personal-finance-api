from fastapi import Depends
from sqlalchemy.orm import Session

from src.app.service import create_transaction
from src.app.database import get_session


def create_transaction_endpoint(
        session: Session = Depends(get_session),
):
    return create_transaction(session=session)
