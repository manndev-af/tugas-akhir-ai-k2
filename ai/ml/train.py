from sklearn.metrics import make_scorer, recall_score
from sklearn.model_selection import StratifiedKFold


def cv_strategy():
    return StratifiedKFold(n_splits=5, shuffle=True, random_state=42)


def scorers():
    return {
        "macro_f1": "f1_macro",
        "recall_tinggi": make_scorer(
            recall_score, labels=["tinggi"], average="macro", zero_division=0
        ),
    }


def compare_models(x_train, y_train, output="reports/model/experiments/hasil_cv.csv"):
    """TODO ME-02 / Firdaus: cross_validate four candidates, return_train_score=True.

    Acceptance: fold scores and means saved; initial matrix uses OOF predictions;
    diagnose under/overfitting; no held-out data passed to this function.
    """
    raise NotImplementedError("ME-02 / Firdaus: perbandingan CV dan prediksi OOF.")


def train_selected(model, x_train, y_train):
    """TODO ME-01 / Firdaus: fit selected configuration only after train-only CV selection.

    Acceptance: fit reproducible; held-out test set untouched; experiment ID recorded.
    """
    raise NotImplementedError("ME-01 / Firdaus: alur pelatihan belum dijalankan.")
