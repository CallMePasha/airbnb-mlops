import pickle
from contextlib import asynccontextmanager
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, Request
from pydantic import BaseModel, ConfigDict, FiniteFloat


@asynccontextmanager
async def lifespan(app: FastAPI):
    with Path("/artifacts/model.pkl").open("rb") as file:
        app.state.model = pickle.load(file)
    yield


app = FastAPI(title="Airbnb API", lifespan=lifespan)


class ListingInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    latitude: FiniteFloat
    longitude: FiniteFloat
    accommodates: FiniteFloat
    bathrooms: FiniteFloat | None = None
    bedrooms: FiniteFloat | None = None
    beds: FiniteFloat | None = None
    minimum_nights: FiniteFloat | None = None
    neighbourhood_cleansed: str
    property_type: str
    room_type: str


@app.post("/predict")
def predict(data: ListingInput, request: Request):
    features = pd.DataFrame([data.model_dump()])
    prediction = request.app.state.model.predict(features)[0]
    return {"prediction": float(prediction)}
