"""Shared order and supported synthetic-data bounds; these are not clinical thresholds."""

FEATURES = {
    "semester": (int, 1, 8),
    "beban_sks": (int, 12, 24),
    "jam_tidur": (float, 3, 10),
    "jam_kerja": (int, 0, 24),
    "jam_layar": (float, 1, 16),
    "olahraga_per_minggu": (int, 0, 5),
    "dukungan_sosial": (int, 1, 5),
    "ipk": (float, 1.5, 4.0),
}


FEATURE_NAMES = tuple(FEATURES)


"""Explicit academic confusion-matrix order; probability order comes from model.classes_."""


CLASS_LABELS = ("rendah", "sedang", "tinggi")
