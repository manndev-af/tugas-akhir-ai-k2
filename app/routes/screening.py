from flask import Blueprint, current_app, jsonify, render_template, request

from app.services.screening import screen
from shared.features import FEATURES
from shared.schemas import parse_screening

bp = Blueprint("screening", __name__)


@bp.get("/screening")
def form():
    return render_template("screening.html", features=FEATURES)


@bp.post("/screening")
def submit():
    try:
        if request.is_json:
            payload = request.get_json()
        else:
            if any(len(request.form.getlist(key)) != 1 for key in request.form):
                raise ValueError("Kolom duplikat tidak diizinkan.")
            payload = request.form.to_dict()
            payload.pop("csrf_token", None)
            payload["consent"] = payload.get("consent") == "true"
            for name in FEATURES:
                if name in payload:
                    payload[name] = float(payload[name])
        features = parse_screening(payload)
    except (ValueError, TypeError, OverflowError):
        message = "Periksa delapan isian, rentang nilai, dan persetujuan."
        if request.is_json:
            return jsonify(success=False, error=message), 400
        return render_template("screening.html", features=FEATURES, error=message), 400
    result = screen(features)
    if request.is_json:
        return jsonify(success=True, data=result)
    return render_template(
        "result.html", result=result, contact=current_app.config["COUNSELOR_CONTACT"]
    )
