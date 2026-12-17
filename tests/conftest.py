import pandas as pd
import pytest

from src.train import build_pipeline, prepare_data


@pytest.fixture
def sample_data():
    data = pd.DataFrame({
        "listing_id": [1, 2, 3, 4, 5],
        "snapshot_date": ["2026-03-21"] * 5,
        "latitude": [51.4, 51.5, 51.6, 51.4, 51.5],
        "longitude": [-0.1, -0.2, -0.3, -0.2, -0.1],
        "accommodates": [2, 4, 1, 3, 5],
        "bathrooms": [1.0, 2.0, None, 1.0, 2.0],
        "bedrooms": [1.0, 2.0, 1.0, None, 3.0],
        "beds": [1.0, 2.0, 1.0, 2.0, 3.0],
        "minimum_nights": [1.0, 2.0, 1.0, None, 3.0],
        "neighbourhood_cleansed": ["Camden", "Camden", "Hackney", "Hackney", "Camden"],
        "property_type": ["Apartment", "House", "Apartment", "House", "House"],
        "room_type": ["Entire home", "Entire home", "Private room", "Private room", "Entire home"],
        "price": [100.0, 200.0, 80.0, 120.0, 250.0],
    })
    duplicate = data.iloc[[0]].copy()
    duplicate["listing_id"] = 6
    return pd.concat([data, duplicate], ignore_index=True)


@pytest.fixture
def prepared_data(sample_data):
    return prepare_data(sample_data)


@pytest.fixture
def trained_pipeline(prepared_data):
    X, y = prepared_data
    pipeline = build_pipeline(X)
    pipeline.fit(X, y)
    return pipeline
