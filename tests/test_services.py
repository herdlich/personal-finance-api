import sys
import os
from decimal import Decimal

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.app.service import (
    create_account,
    create_category,
    create_transaction,
    list_accounts,
    list_categories,
    list_transactions,
    get_account,
    get_transaction,
    delete_transaction,
    get_summary_report,
)

from src.app.schemas import (
    OperationType,
    AccountCreate,
    CategoryCreate,
    TransactionCreate,
)

from src.app import models


def create_test_data(session):
    test_account = create_account(
        session=session, data=AccountCreate(name="Test account")
    )
    test_category = create_category(
        session=session, data=CategoryCreate(name="Test category")
    )

    transaction_data = TransactionCreate(
        name="Test transaction",
        amount=999.9,
        operation_type="income",
        account_id=test_account.account_id,
        category_id=test_category.category_id,
    )

    test_transaction = create_transaction(session=session, data=transaction_data)

    return (
        test_account.account_id,
        test_category.category_id,
        test_transaction.transaction_id,
    )


# =============================================
#             TESTS FOR CREATION
# =============================================


def test_create_account(db_session):
    data = AccountCreate(name="Test account")

    response = create_account(session=db_session, data=data)

    assert response.name == "Test account"
    assert response.balance == Decimal("0.00")
    assert response.account_id is not None

    db_session.expire_all()

    data_from_db = db_session.get(models.Account, response.account_id)

    assert data_from_db.name == "Test account"
    assert data_from_db.balance == Decimal("0.00")


def test_create_category(db_session):
    data = CategoryCreate(name="Test category")

    response = create_category(session=db_session, data=data)

    assert response.name == "Test category"
    assert response.category_id is not None

    db_session.expire_all()

    data_from_db = db_session.get(models.Category, response.category_id)

    assert data_from_db.name == "Test category"


def test_create_transaction(db_session):
    test_account = create_account(db_session, AccountCreate(name="Test"))
    test_category = create_category(db_session, CategoryCreate(name="Test"))

    data = TransactionCreate(
        name="Test transaction",
        amount=999.9,
        operation_type="income",
        account_id=test_account.account_id,
        category_id=test_category.category_id,
    )

    response = create_transaction(session=db_session, data=data)

    assert response.name == "Test transaction"
    assert response.amount == Decimal("999.90")
    assert response.operation_type == OperationType.INCOME
    assert response.transaction_id is not None

    db_session.expire_all()

    data_from_db = db_session.get(models.Transaction, response.transaction_id)

    assert data_from_db.name == "Test transaction"
    assert data_from_db.operation_type == OperationType.INCOME


# =============================================
#             TESTS FOR GET LISTS
# =============================================


def test_list_accounts(db_session):
    create_test_data(db_session)
    create_account(db_session, AccountCreate(name="Test account N2"))

    response = list_accounts(db_session)

    assert isinstance(response, list)

    assert len(response) == 2
    assert response[0].name == "Test account"
    assert response[0].account_id is not None
    assert response[0].balance == Decimal("999.90")

    assert response[0].name == "Test account"
    assert response[1].name == "Test account N2"


def test_list_categories(db_session):
    create_test_data(db_session)
    create_category(db_session, CategoryCreate(name="Test category N2"))

    response = list_categories(db_session)

    assert isinstance(response, list)

    assert len(response) == 2
    assert response[0].name == "Test category"
    assert response[0].category_id is not None

    assert response[0].name == "Test category"
    assert response[1].name == "Test category N2"


def test_list_transactions(db_session):
    account_id, category_id, _ = create_test_data(db_session)

    transaction_data = TransactionCreate(
        name="Test transaction N2",
        amount=100,
        operation_type="expense",
        account_id=account_id,
        category_id=category_id,
    )
    create_transaction(db_session, transaction_data)

    response = list_transactions(db_session)

    assert isinstance(response, list)

    assert len(response) == 2
    assert response[0].name == "Test transaction N2"
    assert response[0].amount == Decimal("100.00")
    assert response[0].operation_type == OperationType.EXPENSE

    assert response[0].name == "Test transaction N2"
    assert response[1].name == "Test transaction"


# =============================================
#             TESTS FOR GET BY ID
# =============================================


def test_get_account_by_id(db_session):
    account_id, _, _ = create_test_data(db_session)

    response = get_account(db_session, account_id)

    assert response.name == "Test account"
    assert response.balance is not None


def test_get_transaction_by_id(db_session):
    _, _, transaction_id = create_test_data(db_session)

    response = get_transaction(db_session, transaction_id)

    assert response.name == "Test transaction"
    assert response.amount == Decimal("999.90")
    assert response.operation_type == OperationType.INCOME


# =============================================
#           TEST DELETE TRANSACTION
# =============================================


def test_delete_transaction_by_id(db_session):
    account_id, _, transaction_id = create_test_data(db_session)
    account = db_session.get(models.Account, account_id)
    assert account.balance == Decimal("999.90")

    response = delete_transaction(db_session, transaction_id)

    assert isinstance(response, dict)

    expected_response = {
        "transaction_id": transaction_id,
        "status": "deleted",
    }

    assert response == expected_response

    deleted_list = list_transactions(db_session)

    assert isinstance(deleted_list, list)
    assert len(deleted_list) == 0

    db_session.expire_all()

    recheck_account = db_session.get(models.Account, account_id)
    assert recheck_account.balance == Decimal("0.00")


# =============================================
#           TEST GET SUMMMARY REPORT
# =============================================


def test_get_summary_report(db_session):
    account_id, category_id, _ = create_test_data(db_session)

    transaction_data = TransactionCreate(
        name="Test transaction",
        amount=100,
        operation_type="expense",
        account_id=account_id,
        category_id=category_id,
    )

    created_transaction = create_transaction(db_session, transaction_data)
    assert created_transaction.name == "Test transaction"

    response = get_summary_report(db_session)

    assert isinstance(response, dict)

    assert response["total_income"] == Decimal("999.90")
    assert response["total_expense"] == Decimal("100.00")
    assert response["net_balance"] == Decimal("899.90")
