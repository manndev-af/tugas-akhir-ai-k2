import pytest

from shared.features import FEATURE_NAMES, FEATURES
from shared.schemas import parse_screening


def test_order_and_excluded_audit_features():
    assert FEATURE_NAMES == (
        "semester",
        "beban_sks",
        "jam_tidur",
        "jam_kerja",
        "jam_layar",
        "olahraga_per_minggu",
        "dukungan_sosial",
        "ipk",
    )
    assert "jenis_kelamin" not in FEATURE_NAMES
    assert "id_responden" not in FEATURE_NAMES


@pytest.mark.parametrize("bound", [1, 2])
def test_boundaries(bound):
    features = {name: spec[bound] for name, spec in FEATURES.items()}
    assert parse_screening(features | {"consent": True}) == features


@pytest.mark.parametrize("value", [True, "4", None, float("nan"), float("inf"), -1, 2.5])
def test_invalid_integer(payload, value):
    payload["semester"] = value
    with pytest.raises(ValueError):
        parse_screening(payload)
