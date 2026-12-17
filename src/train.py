import os
import pickle
from pathlib import Path

import boto3
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def read_s3_csv(bucket, key):
    s3 = boto3.client(
        "s3",
        endpoint_url=os.environ["S3_ENDPOINT_URL"],
        aws_access_key_id=os.environ["KEY_ID"],
        aws_secret_access_key=os.environ["ACCESS_KEY"],
        region_name=os.environ["S3_REGION"],
    )
    response = s3.get_object(Bucket=bucket, Key=key)
    with response["Body"] as body:
        return pd.read_csv(body)


def prepare_data(df):
    df = df.drop(columns=["listing_id", "snapshot_date"])
    df = df.drop_duplicates()

    X = df.drop(columns="price")
    y = df["price"]
    return X, y


def build_pipeline(X):
    numeric_columns = X.select_dtypes(include="number").columns.to_list()
    category_columns = X.select_dtypes(include="str").columns.to_list()
    numeric_pipeline = Pipeline([
        ("fill", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ])
    categorical_pipeline = Pipeline([
        ("fill", SimpleImputer(strategy="constant", fill_value="missing")),
        ("encode", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    preprocessor = ColumnTransformer([
        ("numbers", numeric_pipeline, numeric_columns),
        ("category", categorical_pipeline, category_columns),
    ])
    pipeline = Pipeline([
        ("prepare", preprocessor),
        ("model", Ridge(alpha=1.0)),
    ])
    return pipeline


def main():
    df = read_s3_csv(os.environ["S3_BUCKET"], os.environ["S3_KEY"])
    X, y = prepare_data(df)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    pipeline = build_pipeline(X_train)
    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)

    print(f"MAE: {mean_absolute_error(y_test, predictions):.2f}")
    print(f"RMSE: {np.sqrt(mean_squared_error(y_test, predictions)):.2f}")
    print(f"R2: {r2_score(y_test, predictions):.3f}")

    artifacts_dir = Path("/artifacts")
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    model_path = artifacts_dir / "model.pkl"
    with model_path.open("wb") as file:
        pickle.dump(pipeline, file)
    print(f"Модель сохранена: {model_path}")


if __name__ == "__main__":
    main()
