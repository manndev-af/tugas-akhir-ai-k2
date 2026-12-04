from data.preprocess import split_dataset
from shared.features import FEATURE_NAMES, FEATURES


def test_split_preserves_fairness_indices():
    import pandas as pd

    frame = pd.DataFrame({name: [spec[1]] * 30 for name, spec in FEATURES.items()})
    frame["risiko_stres"] = ["rendah", "sedang", "tinggi"] * 10
    frame["jenis_kelamin"] = ["L", "P"] * 15
    x_train, x_test, y_train, y_test = split_dataset(frame)
    assert len(x_train) == 24 and len(x_test) == 6
    assert set(x_train.index).isdisjoint(x_test.index)
    assert list(x_train.columns) == list(FEATURE_NAMES)
    assert y_test.value_counts().to_dict() == {"rendah": 2, "sedang": 2, "tinggi": 2}
    assert x_train.index.equals(y_train.index)
