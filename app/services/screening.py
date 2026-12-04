from pathlib import Path
from uuid import uuid4

from flask import current_app

from ai.ml.predict import predict_screening as model_predict
from app.database import save_screening

"""Flask boundary only; screening data never enters optional LLM/RAG modules."""


def predict_screening(features: dict) -> dict:
    return model_predict(features, Path(current_app.config["MODEL_DIR"]).resolve())


DISCLAIMER = "Hasil ini bukan diagnosis medis atau psikologis."


MESSAGES = {
    "rendah": "Pertahankan kebiasaan baik. Dukungan konseling tetap dapat dipilih jika dibutuhkan.",
    "sedang": "Pertimbangkan berbicara dengan konselor kampus untuk memperoleh dukungan.",
    "tinggi": "Tawaran konseling diprioritaskan; hasil perlu ditinjau konselor berwenang.",
}


def screen(features):
    prediction = predict_screening(features)
    respondent_id = uuid4().hex
    save_screening(respondent_id, prediction)
    return {
        "respondent_id": respondent_id,
        **prediction,
        "referral_message": MESSAGES[prediction["category"]],
        "disclaimer": DISCLAIMER,
        "counselor_contact": current_app.config["COUNSELOR_CONTACT"]
        or "Belum dikonfigurasi. Tanyakan layanan yang tersedia kepada pihak kampus.",
    }
