from fastapi.testclient import TestClient
import sys
import os
# Menambahkan direktori induk ke path agar bisa mengimpor 'main'
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import app

client = TestClient(app)

def test_create_item():
    payload = {
        "id": 1,
        "name": "ITEM TEST",
        "description": "For unit test",
        "price": 99.9
    }
    
    response = client.post("/items/", json=payload)
    assert response.status_code == 200
    assert response.json() == payload

def test_read_item():
    # Asumsi item dengan ID 1 sudah dibuat dari test sebelumnya
    response = client.get("/items/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["name"] == "ITEM TEST"

    # Diasumsikan 'client' sudah diinisialisasi dari TestClient
# dan item dengan ID 1 sudah ada dari test_create_item()

def test_update_item():
    payload = {
        "id": 1,
        "name": "ITEM TEST UPDATED",
        "description": "Updated description",
        "price": 150.0
    }
    
    response = client.put("/items/1", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "ITEM TEST UPDATED"
    assert data["price"] == 150.0

def test_delete_item():
    # Menghapus item dengan ID 1
    response = client.delete("/items/1")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Item 1 deleted"
    
    # Memastikan item tersebut benar-benar sudah tidak ada
    response = client.get("/items/1")
    assert response.status_code == 404