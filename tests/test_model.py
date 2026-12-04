import json

import pytest
from sklearn.pipeline import Pipeline

from ai.ml.improve import grid_search
from ai.ml.models import candidate_models
from ai.ml.predict import ModelUnavailable
from ai.ml.train import cv_strategy
from app.services.screening import predict_screening


def test_probability_mapping_and_threshold(app, payload, model_artifact):
    payload.pop("consent")
    with app.app_context():
        result = predict_screening(payload)
    assert result["probabilities"] == {"sedang": 0.6, "tinggi": 0.25, "rendah": 0.15}
    assert result["category"] == "tinggi"
    assert result["model_version"] == "test-only-v1"


@pytest.mark.parametrize("threshold,expected", [(0.25, "tinggi"), (0.251, "sedang")])
def test_exact_threshold_and_argmax(app, payload, model_artifact, threshold, expected):
    model_artifact["high_risk_threshold"] = threshold
    (app.config["MODEL_DIR"] / "metadata.json").write_text(json.dumps(model_artifact))
    payload.pop("consent")
    with app.app_context():
        assert predict_screening(payload)["category"] == expected


@pytest.mark.parametrize(
    "field,value",
    [
        ("feature_names", ["ipk"]),
        ("class_labels", ["tinggi", "sedang", "rendah"]),
        ("sklearn_version", "wrong-version"),
        ("high_risk_threshold", -0.1),
        ("high_risk_threshold", True),
        ("model_version", ""),
    ],
)
def test_incompatible_metadata(app, payload, model_artifact, field, value):
    model_artifact[field] = value
    (app.config["MODEL_DIR"] / "metadata.json").write_text(json.dumps(model_artifact))
    payload.pop("consent")
    with app.app_context(), pytest.raises(ModelUnavailable):
        predict_screening(payload)


def test_model_loaded_once_per_process(app, payload, model_artifact, monkeypatch):
    from concurrent.futures import ThreadPoolExecutor
    from time import sleep

    import ai.ml.predict as inference
    from app import create_app

    original = inference.joblib.load
    calls = []

    def tracked_load(path):
        calls.append(path)
        sleep(0.02)  # Force overlap so concurrent first loads exercise cache synchronization.
        return original(path)

    monkeypatch.setattr(inference.joblib, "load", tracked_load)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(inference.load_model, [app.config["MODEL_DIR"]] * 4))
    restarted = create_app(dict(app.config))
    create_app(dict(app.config))
    payload.pop("consent")
    with restarted.app_context():
        assert predict_screening(payload)["category"] == "tinggi"
        assert predict_screening(payload)["category"] == "tinggi"
    assert len(calls) == 1


def test_model_factories_and_cv():
    models = candidate_models()
    assert set(models) == {"Baseline", "LogReg", "RandomForest", "MLP"}
    assert models["Baseline"].strategy == "most_frequent"
    for name in ("LogReg", "MLP"):
        assert isinstance(models[name], Pipeline)
        assert "standardscaler" in models[name].named_steps
    assert cv_strategy().n_splits == 5
    assert cv_strategy().random_state == 42
    search = grid_search(models["LogReg"], {"logisticregression__C": [0.1, 1]})
    assert search.scoring == "f1_macro"
