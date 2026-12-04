from flask import Blueprint, render_template

from app.database import class_counts, priority_rows
from app.services.counselor import counselor_required

bp = Blueprint("counselor", __name__)


@bp.get("/prioritas")
@counselor_required
def priority():
    counts = class_counts()
    return render_template(
        "prioritas.html", rows=priority_rows(), counts=counts, total=sum(counts.values())
    )
