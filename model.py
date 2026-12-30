from pathlib import Path

import joblib


MODEL_PATH = (
    Path(__file__).parent / "model.joblib"
    )

model = joblib.load(MODEL_PATH)


def predict_price(
    area: float,
    rooms: int,
    distance: float        
    ) -> float:
    
    features = [[
        area,
        rooms,
        distance
    ]]

    price = float(
        model.predict(features)[0]
    )

    return round(max(price, 0), 2)


def predict_prices(
    features: list[list[float]]     
    ) -> list[float]:
    
    predictions = model.predict(features)

    return [
        round(max(float(price), 0), 2)
        for price in predictions    
            ]