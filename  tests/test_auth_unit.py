import sys
import os

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from app import app


def test_login_success():
    client = app.test_client()
    response = client.post(
        "/login",
        data={"login": "admin", "password": "1234"}
    )
    assert response.status_code == 200


def test_login_missing_fields():
    client = app.test_client()
    response = client.post(
        "/login",
        data={"login": "", "password": ""}
    )
    assert response.status_code == 400


def test_login_invalid_password():
    client = app.test_client()
    response = client.post(
        "/login",
        data={"login": "admin", "password": "0000"}
    )
    assert response.status_code == 401
