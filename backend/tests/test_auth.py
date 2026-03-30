"""Tests for authentication endpoints."""


def test_register_success(client):
    """Test successful user registration."""
    response = client.post("/api/auth/register", json={
        "username": "newuser",
        "email": "new@example.com",
        "password": "securepass123",
    })
    assert response.status_code == 201
    data = response.get_json()
    assert "access_token" in data
    assert data["user"]["username"] == "newuser"
    assert data["user"]["email"] == "new@example.com"


def test_register_duplicate_email(client, db):
    """Test registration with duplicate email fails."""
    payload = {"username": "user1", "email": "dup@example.com", "password": "pass123456"}
    client.post("/api/auth/register", json=payload)

    payload["username"] = "user2"
    response = client.post("/api/auth/register", json=payload)
    assert response.status_code == 409


def test_register_invalid_email(client, db):
    """Test registration with invalid email fails."""
    response = client.post("/api/auth/register", json={
        "username": "user1",
        "email": "not-an-email",
        "password": "pass123456",
    })
    assert response.status_code == 400


def test_register_short_password(client, db):
    """Test registration with short password fails."""
    response = client.post("/api/auth/register", json={
        "username": "user1",
        "email": "ok@example.com",
        "password": "12",
    })
    assert response.status_code == 400


def test_login_success(client, db):
    """Test successful login."""
    client.post("/api/auth/register", json={
        "username": "loginuser",
        "email": "login@example.com",
        "password": "mypassword",
    })
    response = client.post("/api/auth/login", json={
        "email": "login@example.com",
        "password": "mypassword",
    })
    assert response.status_code == 200
    assert "access_token" in response.get_json()


def test_login_wrong_password(client, db):
    """Test login with wrong password fails."""
    client.post("/api/auth/register", json={
        "username": "loginuser2",
        "email": "login2@example.com",
        "password": "correctpass",
    })
    response = client.post("/api/auth/login", json={
        "email": "login2@example.com",
        "password": "wrongpass",
    })
    assert response.status_code == 401


def test_me_authenticated(client, auth_headers):
    """Test /me returns current user when authenticated."""
    response = client.get("/api/auth/me", headers=auth_headers)
    assert response.status_code == 200
    data = response.get_json()
    assert data["username"] == "testuser"


def test_me_unauthenticated(client, db):
    """Test /me fails without authentication."""
    response = client.get("/api/auth/me")
    assert response.status_code == 401
