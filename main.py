from fastapi import FastAPI, HTTPException, Body

from schemas import Appartment, Prediction
from model import predict_price, predict_prices

from typing import Annotated




app = FastAPI(
    title="Appartment price API",
    description="Сервис прогнозирования стоимости объектов недвижимости",
    version="1.0.0"
)


@app.get("/health",
         tags=["Service"],
         summary="Проверка состояния сервиса"
         )
def health():
    return {"status": "ok"}


@app.post(
        "/predict",
        response_model=Prediction,
        tags=["Prediction"],
        summary="Прогноз стоимости квартиры"
        )
def predict(data: Appartment):
    """
    Рассчитывает стоимость квартиры по её характеристикам.
    """
    price = predict_price(**data.model_dump())

    return Prediction(price=price)


@app.post(
    "/predict/batch",
    response_model=list[Prediction],
    tags=["Prediction"],
    summary="Пакетное прогнозирование"
)
def predict_batch(
    data: Annotated[
        list[Appartment],
        Body(min_length=1, max_length=10)
    ]
        
):

    features = [
        [
            apartment.area,
            apartment.rooms,
            apartment.distance
        ]
        for apartment in data
        ]

    prices = predict_prices(features)
    return [
        Prediction(price=price)
        for price in prices
    ]
