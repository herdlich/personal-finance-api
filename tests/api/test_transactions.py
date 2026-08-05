import sys
import os
from decimal import Decimal

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )
    )
)

from src.app import models
from src.app.schemas import OperationType

# =============================================
#               POSITIVE TESTS
# =============================================


def test_create_transaction_endpoint(client, db_session):
    response_account = client.post(
        "/accounts",
        json={"name": "Test account"}
    )

    assert response_account.status_code == 200

    account_id = response_account.json()["account_id"]

    response_category = client.post(
        "/categories",
        json={"name": "Salary"}
    )

    assert response_category.status_code == 200

    category_id = response_category.json()["category_id"]

    response_create = client.post(
        "/transactions",
        json={
            "name": "August salary",
            "amount": "1000.00",
            "operation_type": "income",
            "account_id": account_id,
            "category_id": category_id,
        }
    )

    assert response_create.status_code == 200

    r_json = response_create.json()

    assert r_json["transaction_id"] is not None
    assert r_json["name"] == "August salary"
    assert r_json["amount"] == "1000.00"
    assert r_json["operation_type"] == OperationType.INCOME
    assert r_json["account_id"] == account_id
    assert r_json["category_id"] == category_id

    data_from_db = db_session.get(
        models.Transaction,
        r_json["transaction_id"]
    )

    assert data_from_db is not None
    assert data_from_db.name == "August salary"
    assert data_from_db.amount == Decimal("1000.00")
    assert data_from_db.operation_type == OperationType.INCOME
    assert data_from_db.account_id == account_id
    assert data_from_db.category_id == category_id


def test_get_transaction_endpoint(client):
    response_account = client.post(
        "/accounts",
        json={"name": "Test account"}
    )

    assert response_account.status_code == 200

    account_id = response_account.json()["account_id"]

    response_category = client.post(
        "/categories",
        json={"name": "Food"}
    )

    assert response_category.status_code == 200

    category_id = response_category.json()["category_id"]

    response_create = client.post(
        "/transactions",
        json={
            "name": "Lunch",
            "amount": "15.50",
            "operation_type": "expense",
            "account_id": account_id,
            "category_id": category_id,
        }
    )

    assert response_create.status_code == 200

    transaction_id = response_create.json()["transaction_id"]

    response_get = client.get(
        f"/transactions/{transaction_id}"
    )

    assert response_get.status_code == 200

    r_json = response_get.json()

    assert r_json["transaction_id"] == transaction_id
    assert r_json["name"] == "Lunch"
    assert r_json["amount"] == "15.50"
    assert r_json["operation_type"] == OperationType.EXPENSE
    assert r_json["account_id"] == account_id
    assert r_json["category_id"] == category_id


def test_list_transactions_endpoint(client):
    response_account = client.post(
        "/accounts",
        json={"name": "Test account"}
    )

    assert response_account.status_code == 200

    account_id = response_account.json()["account_id"]

    response_category = client.post(
        "/categories",
        json={"name": "Operations"}
    )

    assert response_category.status_code == 200

    category_id = response_category.json()["category_id"]

    payload = [
        {
            "name": "Salary",
            "amount": "1000.00",
            "operation_type": "income",
            "account_id": account_id,
            "category_id": category_id,
        },
        {
            "name": "Office supplies",
            "amount": "25.50",
            "operation_type": "expense",
            "account_id": account_id,
            "category_id": category_id,
        },
    ]

    created_transactions = []

    for transaction in payload:
        response_create = client.post(
            "/transactions",
            json=transaction
        )

        assert response_create.status_code == 200

        created_transactions.append(response_create.json())

    response_list = client.get("/transactions")

    assert response_list.status_code == 200

    transactions_by_id = {
        transaction["transaction_id"]: transaction
        for transaction in response_list.json()
    }

    for created_transaction in created_transactions:
        transaction_from_list = transactions_by_id[
            created_transaction["transaction_id"]
        ]

        assert transaction_from_list["name"] == created_transaction["name"]
        assert transaction_from_list["amount"] == created_transaction["amount"]
        assert (
            transaction_from_list["operation_type"]
            == created_transaction["operation_type"]
        )
        assert transaction_from_list["account_id"] == account_id
        assert transaction_from_list["category_id"] == category_id


def test_delete_transaction_endpoint(client):
    response_account = client.post(
        "/accounts",
        json={"name": "Test account"}
    )

    assert response_account.status_code == 200

    account_id = response_account.json()["account_id"]

    response_category = client.post(
        "/categories",
        json={"name": "Operations"}
    )

    assert response_category.status_code == 200

    category_id = response_category.json()["category_id"]

    payload = [
        {
            "name": "Salary",
            "amount": "1000.00",
            "operation_type": "income",
            "account_id": account_id,
            "category_id": category_id,
        },
        {
            "name": "Office supplies",
            "amount": "25.50",
            "operation_type": "expense",
            "account_id": account_id,
            "category_id": category_id,
        },
    ]

    created_transactions = []

    for transaction in payload:
        response_create = client.post(
            "/transactions",
            json=transaction
        )

        assert response_create.status_code == 200

        created_transactions.append(response_create.json())

    account_before_delete = client.get(
        f"/accounts/{account_id}"
    )
    assert account_before_delete.status_code == 200
    assert account_before_delete.json()["balance"] == "974.50"

    id_for_delete = created_transactions[1]["transaction_id"]

    response_delete = client.delete(
        f"/transactions/{id_for_delete}",
    )

    assert response_delete.status_code == 200

    assert (
        response_delete.json() == {
            "transaction_id": id_for_delete,
            "status": "deleted",
        }
    )

    response_list_transactions = client.get(
        "/transactions"
    )

    assert response_list_transactions.status_code == 200

    assert len(response_list_transactions.json()) == 1

    account_after_delete = client.get(
        f"/accounts/{account_id}"
    )
    assert account_after_delete.status_code == 200
    assert account_after_delete.json()["balance"] == "1000.00"
