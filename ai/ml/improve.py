from sklearn.model_selection import GridSearchCV

from ai.ml.train import cv_strategy


def grid_search(model, parameter_grid):
    """Unfitted train-only search; caller supplies reviewed class_weight/parameter grid."""
    return GridSearchCV(model, parameter_grid, scoring="f1_macro", cv=cv_strategy(), refit=True)


def compare_improvements(x_train, y_train, output="reports/model/experiments/hasil_perbaikan.csv"):
    """TODO ME-03 / Firdaus: class weights and grid tuning (at least two strategies).

    Acceptance: reproducible before/after CV table, same folds, held-out test unseen.
    """
    raise NotImplementedError("ME-03 / Firdaus: eksperimen perbaikan berbasis CV latih.")


def select_high_risk_threshold(y_train, oof_probabilities, class_labels):
    """TODO ME-04 / Firdaus: select threshold from train-only cross_val_predict output.

    Acceptance: explicit class mapping; promote high when p_high >= threshold, otherwise
    native argmax; report recall/F1/dangerous misses tradeoff; never accept final test data.
    """
    raise NotImplementedError("ME-04 / Firdaus: pemilihan threshold dari OOF latih.")
