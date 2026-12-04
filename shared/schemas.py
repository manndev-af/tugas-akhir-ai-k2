import math

from shared.features import FEATURE_NAMES, FEATURES


def validate_features(payload):
    if not isinstance(payload, dict):
        raise ValueError("Masukan harus berupa objek.")
    if set(payload) != set(FEATURE_NAMES):
        raise ValueError("Isi tepat delapan fitur; kolom hilang atau tidak dikenal.")
    validated = {}
    for name, (kind, lower, upper) in FEATURES.items():
        value = payload[name]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} harus berupa angka.")
        if not lower <= value <= upper or not math.isfinite(value):
            raise ValueError(f"{name} harus berada pada rentang {lower}–{upper}.")
        if kind is int and not float(value).is_integer():
            raise ValueError(f"{name} harus berupa bilangan bulat.")
        validated[name] = kind(value)
    return validated


def parse_screening(payload):
    if not isinstance(payload, dict) or payload.get("consent") is not True:
        raise ValueError("Persetujuan eksplisit wajib diberikan.")
    return validate_features({key: value for key, value in payload.items() if key != "consent"})
