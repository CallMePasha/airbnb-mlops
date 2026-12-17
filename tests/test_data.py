from io import BytesIO
from unittest.mock import Mock

import pandas as pd

from src.train import prepare_data, read_s3_csv


def test_read_s3_csv(monkeypatch):
    client = Mock()
    client.get_object.return_value = {"Body": BytesIO(b"price,beds\n100,1\n200,2\n")}
    create_client = Mock(return_value=client)
    monkeypatch.setattr("src.train.boto3.client", create_client)
    monkeypatch.setenv("S3_ENDPOINT_URL", "https://example.com")
    monkeypatch.setenv("S3_REGION", "test-region")
    monkeypatch.setenv("KEY_ID", "test-key")
    monkeypatch.setenv("ACCESS_KEY", "test-secret")

    result = read_s3_csv("test-bucket", "data.csv")

    create_client.assert_called_once_with(
        "s3",
        endpoint_url="https://example.com",
        aws_access_key_id="test-key",
        aws_secret_access_key="test-secret",
        region_name="test-region",
    )
    client.get_object.assert_called_once_with(Bucket="test-bucket", Key="data.csv")
    pd.testing.assert_frame_equal(result, pd.DataFrame({"price": [100, 200], "beds": [1, 2]}))


def test_prepare_data(sample_data):
    original = sample_data.copy(deep=True)
    X, y = prepare_data(sample_data)

    assert len(X) == len(y) == 5
    assert "listing_id" not in X.columns
    assert "snapshot_date" not in X.columns
    assert "price" not in X.columns
    assert y.tolist() == [100.0, 200.0, 80.0, 120.0, 250.0]
    pd.testing.assert_frame_equal(sample_data, original)
