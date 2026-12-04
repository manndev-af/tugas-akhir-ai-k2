import json
import re

import joblib
import numpy as np
import pytest
import sklearn
from werkzeug.security import generate_password_hash

from app import create_app
from app.database import init_db
from shared.features import FEATURE_NAMES


class TestingModel:
    """TEST ONLY: deterministic provider, never exported as a demo or production model."""

    classes_ = np.array(["sedang", "tinggi", "rendah"])

    def predict_proba(self, frame):
        assert list(frame.columns) == list(FEATURE_NAMES)
        return np.array([[0.6, 0.25, 0.15]])


@pytest.fixture
def app(tmp_path):
    model_dir = tmp_path / "models"
    model_dir.mkdir()
    app = create_app(
        {
            "TESTING": True,
            "SECRET_KEY": "test-secret-only",
            "DATABASE": str(tmp_path / "test.sqlite"),
            "MODEL_DIR": model_dir,
            "COUNSELOR_USERNAME": "test-counselor",
            "COUNSELOR_PASSWORD_HASH": generate_password_hash("test-password"),
            "COUNSELOR_CONTACT": "Kontak khusus pengujian",
        }
    )
    with app.app_context():
        init_db()
    return app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def payload():
    return dict(zip(FEATURE_NAMES, [4, 22, 5.0, 8, 9.0, 2, 3, 3.4], strict=True)) | {
        "consent": True
    }


@pytest.fixture
def model_artifact(app):
    directory = app.config["MODEL_DIR"]
    metadata = {
        "model_name": "TEST ONLY",
        "model_version": "test-only-v1",
        "feature_names": list(FEATURE_NAMES),
        "class_labels": TestingModel.classes_.tolist(),
        "high_risk_threshold": 0.2,
        "training_dataset_type": "test mock",
        "sklearn_version": sklearn.__version__,
        "experiment_reference": "test-fixture-only",
    }
    joblib.dump(TestingModel(), directory / "model.joblib")
    (directory / "metadata.json").write_text(json.dumps(metadata), encoding="utf-8")
    return metadata


@pytest.fixture
def token(client):
    def get_token():
        response = client.get("/screening")
        return re.search(rb'name="csrf-token" content="([^"]+)"', response.data)[1].decode()

    return get_token
