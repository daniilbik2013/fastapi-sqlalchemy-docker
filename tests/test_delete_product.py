from unittest.mock import AsyncMock, MagicMock
from fastapi.testclient import TestClient
from app.main import app
import pytest
from app.routers.dependencies import get_product_repo

client = TestClient(app)

def test_delete_product_success():
    fake_product = MagicMock()
    fake_product.id = 1
    
    mock_product_repo = AsyncMock()
    mock_product_repo.get_product.return_value = fake_product
    app.dependency_overrides[get_product_repo] = lambda: mock_product_repo
    
    try:
        response = client.delete(
            "/products",
            json={
                "product_id": fake_product.id
            }
        )
        assert response.status_code == 200
        assert response.json() == {"status": "ok", "product_id": fake_product.id}
    finally:
        app.dependency_overrides.clear()

def test_delete_product_failed():
    fake_product = MagicMock()
    fake_product.id = 1
    
    mock_product_repo = AsyncMock()
    mock_product_repo.get_product.return_value = fake_product
    app.dependency_overrides[get_product_repo] = lambda: mock_product_repo
    
    try:
        response = client.delete(
            "/products",
            json={
                "product_id": 5
            }
        )
        assert response.status_code == 400
        assert response.json()["detail"] == "Товара с данным id нету"
    finally:
        app.dependency_overrides.clear()