import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )
    )
)


def test_get_summary_report_endpoint(client):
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

    for transaction in payload:
        response_create = client.post(
            "/transactions",
            json=transaction
        )

        assert response_create.status_code == 200

    response_report = client.get(
        "/reports/summary"
    )

    assert response_report.status_code == 200

    r_json = response_report.json()

    expected_response = {
        "total_income": "1000.00",
        "total_expense": "25.50",
        "net_balance": "974.50",
    }

    assert r_json == expected_response
