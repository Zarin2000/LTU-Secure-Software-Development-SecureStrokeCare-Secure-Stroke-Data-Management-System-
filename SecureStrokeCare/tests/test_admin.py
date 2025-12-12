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
    """Helper to login with default admin credentials."""
    return client.post(
        "/auth/login",
        data={"username": "admin", "password": "AdminPass123!"},
        follow_redirects=True,
    )


def test_admin_requires_login(client):
    """Unauthenticated user should be redirected when accessing /admin."""
    response = client.get("/admin/", follow_redirects=False)
    # Expect redirect to login (302)
    assert response.status_code in (302, 303)


def test_admin_dashboard_access(client):
    """Admin user should access dashboard successfully."""
    # Login as admin
    response = login_as_admin(client)
    assert b"SecureStrokeCare" in response.data

    # Access dashboard
    response = client.get("/admin/", follow_redirects=True)
    assert response.status_code == 200
    assert b"Admin Dashboard" in response.data
