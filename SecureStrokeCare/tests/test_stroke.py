import pytest

from SecureStrokeCare.app import create_app


@pytest.fixture
def app():
    app = create_app()
    app.config.update({"TESTING": True})
    return app


@pytest.fixture
def client(app):
    return app.test_client()


def login_as_admin(client):
    return client.post(
        "/auth/login",
        data={"username": "admin", "password": "AdminPass123!"},
        follow_redirects=True,
    )


def test_patients_list_page(client):
    """Patients list should be accessible to logged-in users."""
    login_as_admin(client)
    response = client.get("/patients/", follow_redirects=True)
    assert response.status_code == 200
    assert b"Stroke Patients" in response.data
