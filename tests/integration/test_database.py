import sys
import os

from sqlalchemy import select

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )   
    )
)

from src.app import models


def test_save_data_to_database(db_session):
    account = models.Account(name="Test account")

    db_session.add(account)
    db_session.commit()

    db_session.expire_all()

    statement = select(models.Account)
    accounts = db_session.scalars(statement).all()

    assert len(accounts) == 1
    assert accounts[0].account_id is not None
    assert accounts[0].name == "Test account"


def test_rollback_option(db_session):
    account = models.Account(name="Test account")

    db_session.add(account)
    db_session.flush()

    assert account.account_id is not None

    db_session.rollback()

    statement = select(models.Account)
    accounts = db_session.scalars(statement).all()

    assert accounts == []
