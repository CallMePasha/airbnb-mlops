import pickle

import numpy as np
from fastapi.testclient import TestClient

from src import api


def test_predict(prepared_data, trained_pipeline, tmp_path, monkeypatch):
    X, _ = prepared_data
    model_path = tmp_path / "model.pkl"
    with model_path.open("wb") as file:
        pickle.dump(trained_pipeline, file)
    monkeypatch.setattr(api, "MODEL_PATH", model_path)

    sample = X.iloc[[0]]
    with TestClient(api.app) as client:
        response = client.post("/predict", json=sample.iloc[0].to_dict())
        invalid = client.post("/predict", json={"latitude": 51.4})

    assert response.status_code == 200
    np.testing.assert_allclose(response.json()["prediction"], trained_pipeline.predict(sample)[0])
    assert invalid.status_code == 422
