from flask import Blueprint, render_template

bp = Blueprint("chatbot", __name__)


@bp.get("/chatbot")
def page():
    # Informational page only; external conversations still require human review.
    return render_template("chatbot.html")
