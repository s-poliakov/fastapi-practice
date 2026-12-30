import requests


BASE_URL = "http://127.0.0.1:8000"

def get_prediction(data: dict) -> dict:
    response = requests.post(
    f"{BASE_URL}/predict",
    json=data,
    timeout=5
    )

    response.raise_for_status()

    return response.json()

data = {
    "area": 65,
    "rooms": 2, 
    "distance": 4.5
}

try:
    prediction = get_prediction(data)

    print(
        f"Стоимость: {prediction['price']:,.2f}"
        f"{prediction['currency']}"
    )

except requests.HTTPError as error:
    print('Ошибка API:')
    print(error.response.status_code)
    print(error.response.json())

except requests.RequestException as error:
    print('Ошибка соединения:', error)
    