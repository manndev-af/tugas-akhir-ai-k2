from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

"""Model factories only. No training, model selection or test-set evaluation on import."""


def candidate_models():
    return {
        "Baseline": DummyClassifier(strategy="most_frequent"),
        "LogReg": make_pipeline(
            StandardScaler(), LogisticRegression(class_weight="balanced", max_iter=1000)
        ),
        "RandomForest": RandomForestClassifier(
            n_estimators=200, min_samples_leaf=3, class_weight="balanced", random_state=42
        ),
        "MLP": make_pipeline(
            StandardScaler(),
            MLPClassifier(hidden_layer_sizes=(16,), max_iter=2000, random_state=42),
        ),
    }


def export_model(model, metadata, output_dir="ai/ml/artifacts"):
    """TODO ME-05 / Firdaus: export trusted local model.joblib and metadata.json together.

    Acceptance: docs/API.md validated, exact sklearn version, atomic replacement,
    reload parity including class order and selected threshold; model card updated.
    """
    raise NotImplementedError("ME-05 / Firdaus: ekspor artefak terverifikasi.")
