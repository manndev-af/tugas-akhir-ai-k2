from flask import Blueprint, redirect, render_template, request, session, url_for

from app.services.counselor import authenticate, counselor_required

bp = Blueprint("auth", __name__)


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if authenticate(request.form.get("username", ""), request.form.get("password", "")):
            session.clear()
            session["role"] = "counselor"
            session.permanent = True
            return redirect(url_for("counselor.priority"))
        return render_template("login.html", error="Kredensial tidak valid."), 401
    return render_template("login.html")


@bp.post("/logout")
@counselor_required
def logout():
    session.clear()
    return redirect(url_for("public.index"))
