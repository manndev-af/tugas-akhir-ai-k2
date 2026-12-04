import os
from datetime import timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def settings():
    secret_file = ROOT / "instance" / "secret.key"
    return {
        "SECRET_KEY": os.environ.get("MINDLY_SECRET_KEY")
        or (secret_file.read_text().strip() if secret_file.exists() else None),
        "DATABASE": str(ROOT / "instance" / "mindly.sqlite"),
        "MODEL_DIR": ROOT / "ai" / "ml" / "artifacts",
        "COUNSELOR_USERNAME": os.environ.get("MINDLY_COUNSELOR_USERNAME", ""),
        "COUNSELOR_PASSWORD_HASH": os.environ.get("MINDLY_COUNSELOR_PASSWORD_HASH", ""),
        "COUNSELOR_CONTACT": os.environ.get("MINDLY_COUNSELOR_CONTACT", ""),
        "SESSION_COOKIE_HTTPONLY": True,
        "SESSION_COOKIE_SAMESITE": "Lax",
        "SESSION_COOKIE_SECURE": os.environ.get("MINDLY_COOKIE_SECURE", "0") == "1",
        "PERMANENT_SESSION_LIFETIME": timedelta(minutes=30),
        "MAX_CONTENT_LENGTH": 16 * 1024,
    }
