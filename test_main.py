from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home():
    assert client.get("/").json() == {"message": "Hello Jenkins"}

def test_add():
    assert client.get("/add/2/3").json() == {"result": 5}
