from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_rates_bad_date_format():
    """Test sprawdza, czy system poprawnie odrzuca zły format daty"""
    response = client.get("/currencies/04-06-2026") # Zamiast 2026-06-04
    assert response.status_code == 400
    assert response.json()["detail"] == "Format daty to YYYY-MM-DD"