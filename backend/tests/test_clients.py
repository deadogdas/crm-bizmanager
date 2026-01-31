import pytest

def get_auth_token(client):
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "username": "testuser",
            "password": "testpass123"
        }
    )
    

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "test@example.com",
            "password": "testpass123"
        }
    )
    return response.json()["access_token"]

def test_create_client_with_auth(client):
    token = get_auth_token(client)
    
    response = client.post(
        "/api/v1/clients/",
        json={
            "name": "Test Company",
            "email": "test@company.com",
            "phone": "+7 999 999-99-99"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Company"
    assert data["email"] == "test@company.com"
    assert "id" in data

def test_create_client_without_auth(client):
    response = client.post(
        "/api/v1/clients/",
        json={
            "name": "Test Company",
            "email": "test@company.com"
        }
    )
    
    assert response.status_code == 401

def test_get_clients(client):
    token = get_auth_token(client)
    
    client.post(
        "/api/v1/clients/",
        json={"name": "Company 1", "email": "c1@test.com"},
        headers={"Authorization": f"Bearer {token}"}
    )
    client.post(
        "/api/v1/clients/",
        json={"name": "Company 2", "email": "c2@test.com"},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    response = client.get("/api/v1/clients/")
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2