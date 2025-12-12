import uuid
import pytest

from SecureStrokeCare.app import create_app
from SecureStrokeCare.db_sqlite import get_connection


@pytest.fixture
def app():
    app = create_app()
    app.config.update({"TESTING": True})
    return app


@pytest.fixture
def client(app):
    return app.test_client()


def test_home_page_loads(client):
    """Home page should return HTTP 200."""
    response = client.get("/")
    assert response.status_code == 200
    assert b"SecureStrokeCare" in response.data


def test_register_and_login_flow(client):
    """
    Full happy-path:
    - register a new user
    - then login successfully
    """
    username = f"pytest_{uuid.uuid4().hex[:8]}"
    password = "PytestPass123!"

    # Register
    response = client.post(
        "/auth/register",
        data={
            "username": username,
            "email": "",
            "password": password,
            "confirm_password": password,
        },
        follow_redirects=True,
    )
    assert response.status_code == 200

    # Check user actually exists in DB
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT username FROM users WHERE username = ?", (username,))
    row = cur.fetchone()
    conn.close()
    assert row is not None

    # Login
    response = client.post(
        "/auth/login",
        data={"username": username, "password": password},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"SecureStrokeCare" in response.data
