import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )
    )
)

from src.app import models

# =============================================
#               POSITIVE TESTS
# =============================================


def test_create_category_endpoint(client, db_session):
    response_create = client.post(
        "/categories",
        json={"name": "Food"}
    )

    assert response_create.status_code == 200

    r_json = response_create.json()

    assert r_json["name"] == "Food"
    assert r_json["category_id"] is not None

    data_from_db = db_session.get(
        models.Category,
        r_json["category_id"]
    )

    assert data_from_db is not None
    assert data_from_db.name == "Food"


def test_list_categories_endpoint(client):
    payload = [
        {"name": "Food"},
        {"name": "Transport"},
    ]

    created_categories = []

    for category in payload:
        response_create = client.post(
            "/categories",
            json=category
        )

        assert response_create.status_code == 200

        created_categories.append(response_create.json())

    response_list = client.get("/categories")

    assert response_list.status_code == 200

    categories_by_id = {
        category["category_id"]: category
        for category in response_list.json()
    }

    for created_category in created_categories:
        category_from_list = categories_by_id[
            created_category["category_id"]
        ]

        assert category_from_list["name"] == created_category["name"]