from unittest.mock import AsyncMock, MagicMock
from fastapi.testclient import TestClient
import pytest
import asyncio
from app.routers.dependencies import get_product_repo, get_order_repo
from app.main import app
from tests.fakes import FakeRepo

client = TestClient(app)

def test_create_order_success():
    fake_product = MagicMock()
    fake_product.id = 1
    fake_product.name = "Iphone"
    fake_product.price = 28000
    fake_product.quantity = 5
    mock_product_repo = AsyncMock()
    mock_order_repo = FakeRepo(mock_product_repo)
    mock_product_repo.get_product.return_value = fake_product
    app.dependency_overrides[get_product_repo] = lambda: mock_product_repo
    app.dependency_overrides[get_order_repo] = lambda: mock_order_repo
    
    try:    
        response = client.post(
            "/orders",
            json={
            "product_id": 1,
            "amount": 3
        })
        
        assert response.status_code == 200
        assert fake_product.quantity == 2
    finally:
        app.dependency_overrides.clear()

def test_create_order_failed():
    fake_product = MagicMock()
    fake_product.id = 1
    fake_product.name = "Iphone"
    fake_product.price = 28000
    fake_product.quantity = 5
    mock_product_repo = AsyncMock()
    mock_order_repo = FakeRepo(mock_product_repo)
    mock_product_repo.get_product.return_value = fake_product
    app.dependency_overrides[get_product_repo] = lambda: mock_product_repo
    app.dependency_overrides[get_order_repo] = lambda: mock_order_repo
    
    try:    
        response = client.post(
            "/orders",
            json={
            "product_id": 1,
            "amount": 10
        })
        
        assert response.status_code == 400
        assert fake_product.quantity == 5
    finally:
        app.dependency_overrides.clear()