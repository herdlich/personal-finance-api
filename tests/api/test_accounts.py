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


def test_create_account_endpoint(client, db_session):
    response_create = client.post(
        "/accounts",
        json={"name": "Test account"}
    )

    assert response_create.status_code == 200

    r_json = response_create.json()

    assert r_json["name"] == "Test account"
    assert r_json["balance"] == "0.00"
    assert r_json["account_id"] is not None

    data_from_db = db_session.get(models.Account, response_create.json()["account_id"])

    assert data_from_db.name == "Test account"
    assert data_from_db.balance == Decimal("0.00")


def test_get_account_endpoint(client):
    response_create = client.post(
        "/accounts",
        json={"name": "Test account"}
    )

    assert response_create.status_code == 200

    account_id = response_create.json()["account_id"]

    response_get = client.get(
        f"/accounts/{account_id}"
    )

    r_json = response_get.json()

    assert response_get.status_code == 200

    assert r_json["account_id"] == account_id
    assert r_json["name"] == "Test account"
    assert r_json["balance"] == "0.00"


def test_list_accounts_endpoint(client):
    payload = [
        {"name": "Test account N1"},
        {"name": "Test account N2"},
    ]

    created_accounts = []

    for account in payload:
        response_create = client.post(
            "/accounts",
            json=account
        )

        assert response_create.status_code == 200

        created_accounts.append(response_create.json())

    response_list = client.get("/accounts")

    assert response_list.status_code == 200

    accounts_by_id = {
        account["account_id"]: account
        for account in response_list.json()
    }

    for created_account in created_accounts:
        account_from_list = accounts_by_id[
            created_account["account_id"]
        ]

        assert account_from_list["name"] == created_account["name"]
        assert account_from_list["balance"] == created_account["balance"]
