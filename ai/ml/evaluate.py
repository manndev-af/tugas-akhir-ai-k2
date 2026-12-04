def evaluate_multiclass(y_true, y_pred, probabilities, class_labels):
    """TODO ME-06 / Firdaus: macro F1, recall high, per-class P/R/F1, OVR ROC-AUC.

    Acceptance: explicit matrix order rendah/sedang/tinggi, high-as-low count;
    handle undefined ROC-AUC explicitly; final held-out evaluation once after selection.
    """
    raise NotImplementedError("ME-06 / Firdaus: metrik dan artefak evaluasi akhir.")


def analyze_errors(features, y_true, y_pred):
    """TODO ME-07 / Firdaus: factors and missed-high profiles, frequent confusion pairs.

    Acceptance: reproducible aggregate figures; no real row-level data in public reports.
    """
    raise NotImplementedError("ME-07 / Firdaus: analisis kesalahan dan faktor kuesioner.")


def audit_high_risk_recall(y_true, y_pred, offline_gender):
    """TODO QA-01 / Najla: recall high for L/P, group and positive sample counts, disparity.

    Acceptance: zero-positive groups reported undefined, not perfect recall;
    no gender used in inference; k-anonymity review kept in docs/ETHICS.md.
    """
    raise NotImplementedError("QA-01 / Najla: audit fairness offline, bukan input aplikasi.")
