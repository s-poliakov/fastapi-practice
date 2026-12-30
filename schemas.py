from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class Appartment(BaseModel):
    model_config = ConfigDict(extra="forbid")

    area: float = Field(
        gt=0, 
        le=1000,
        description="Площадь квартиры, м2",
        examples=[65.0]
        )
    rooms: int = Field(
        gt=1, 
        le=20, 
        strict=True,
        description="Количество комнат",
        examples=[2]
        )
    distance: float = Field(
        gt=0, 
        le=200,
        description="Расстояние до центра города, км",
        examples=[4.5]
        )

class Prediction(BaseModel):
    price: float = Field(ge=0)
    currency: Literal["RUB"] = "RUB"