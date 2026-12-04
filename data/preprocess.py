from sklearn.model_selection import train_test_split

from shared.features import FEATURE_NAMES


def split_dataset(frame):
    """Preserve row indices for offline fairness joins; scaling belongs in each pipeline."""
    return train_test_split(
        frame.loc[:, list(FEATURE_NAMES)],
        frame["risiko_stres"],
        test_size=0.2,
        stratify=frame["risiko_stres"],
        random_state=42,
    )
