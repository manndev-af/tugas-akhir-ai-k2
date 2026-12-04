from functools import wraps
from hmac import compare_digest

from flask import abort, current_app, session
from werkzeug.security import check_password_hash


def authenticate(username, password):
    expected = current_app.config["COUNSELOR_USERNAME"]
    password_hash = current_app.config["COUNSELOR_PASSWORD_HASH"]
    if not expected or not password_hash:
        return False
    correct_password = check_password_hash(password_hash, password)
    return compare_digest(username.encode(), expected.encode()) and correct_password


def counselor_required(view):
    @wraps(view)
    def protected(*args, **kwargs):
        if session.get("role") != "counselor":
            abort(401)
        return view(*args, **kwargs)

    return protected
