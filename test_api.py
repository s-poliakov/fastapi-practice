from fastapi.testclient import TestClient

from main import app

from model import predict_price


client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_prediction():
    data = {
            "area": 65,
            "rooms": 2, 
            "distance": 4.5
        }
    response = client.post(
        "/predict",
        json=data
    )

    assert response.status_code == 200
    result = response.json()

    assert set(result) == {
        "price",
        "currency"
    }

    assert result["currency"] == 'RUB'
    assert isinstance(result["price"], float)
    assert result["price"] >= 0

    assert result["price"] == predict_price(**data)

def test_invalid_area():
    response = client.post(
        "/predict",
        json={
            "area": -65,
            "rooms": 2, 
            "distance": 4.5
        }
    )

    assert response.status_code == 422

# def test_invalid_appartment():
#     response = client.post(
#         "/predict",
#         json={
#             "area": 20,
#             "rooms": 5, 
#             "distance": 4.5
#         }
#     )

#     assert response.status_code == 400