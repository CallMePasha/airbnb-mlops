import pickle

import numpy as np


def test_pipeline_predictions(prepared_data, trained_pipeline):
    X, _ = prepared_data
    new_data = X.iloc[:2].copy()
    new_data.loc[new_data.index[0], "beds"] = np.nan
    new_data.loc[new_data.index[0], "property_type"] = "New category"

    predictions = trained_pipeline.predict(new_data)

    assert len(predictions) == len(new_data)
    assert np.isfinite(predictions).all()
    imputer = trained_pipeline.named_steps["prepare"].named_transformers_["numbers"].named_steps["fill"]
    assert imputer.statistics_[list(X.select_dtypes(include="number").columns).index("beds")] == 2.0


def test_pipeline_save_load(prepared_data, trained_pipeline, tmp_path):
    X, _ = prepared_data
    model_path = tmp_path / "model.pkl"
    with model_path.open("wb") as file:
        pickle.dump(trained_pipeline, file)
    with model_path.open("rb") as file:
        loaded_pipeline = pickle.load(file)

    np.testing.assert_allclose(loaded_pipeline.predict(X), trained_pipeline.predict(X))
