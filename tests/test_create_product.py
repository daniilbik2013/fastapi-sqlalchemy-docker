from unittest.mock import AsyncMock, MagicMock
from fastapi.testclient import TestClient
from app.main import app
import pytest
from app.routers.dependencies import get_product_repo

client = TestClient(app)

def test_create_product():
    fake_product = MagicMock()
    fake_product.name = "iphone"
    fake_product.price = 200000
    fake_product.quantity = 20
    
    mock_product_repo = AsyncMock()
    mock_product_repo.create_product.return_value = fake_product
    app.dependency_overrides[get_product_repo] = lambda: mock_product_repo
    try:
        response = client.post(
            "/products",
            json={
                "name": fake_product.name,
                "price": fake_product.price,
                "quantity": fake_product.quantity
            }
        )
        
        assert response.status_code == 200
        assert response.json() == {"status": "ok", "product_id": fake_product.id}
    finally:
        app.dependency_overrides.clear()