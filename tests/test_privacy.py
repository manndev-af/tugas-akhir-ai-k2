import re

import pytest

from app.database import get_db, init_db


def post(client, token, payload):
    return client.post("/screening", json=payload, headers={"X-CSRFToken": token()})


def test_csrf_required(client, payload):
    assert client.post("/screening", json=payload).status_code == 400
    assert client.post("/login", data={}).status_code == 400
    assert client.post("/logout").status_code == 400


def test_five_submissions_minimal_logs(app, client, token, payload, model_artifact):
    responses = [post(client, token, payload) for _ in range(5)]
    assert all(response.status_code == 200 for response in responses)
    ids = [response.json["data"]["respondent_id"] for response in responses]
    assert len(set(ids)) == 5
    assert all(re.fullmatch(r"[0-9a-f]{32}", identifier) for identifier in ids)
    with app.app_context():
        db = get_db()
        assert [row[1] for row in db.execute("PRAGMA table_info(screening_audit)")] == [
            "respondent_id",
            "created_at",
            "category",
        ]
        assert [row[1] for row in db.execute("PRAGMA table_info(counselor_priority)")] == [
            "respondent_id",
            "high_probability",
        ]
        assert db.execute("SELECT COUNT(*) FROM screening_audit").fetchone()[0] == 5
        init_db()
        assert db.execute("SELECT COUNT(*) FROM screening_audit").fetchone()[0] == 5


def test_priority_requires_authentication(client):
    response = client.get("/prioritas")
    assert response.status_code == 401
    assert b"ID acak" not in response.data


def test_screening_independent_of_optional_llm(client, token, payload, model_artifact, monkeypatch):
    monkeypatch.setenv("LLM_ENABLED", "true")
    monkeypatch.setenv("LLM_TIMEOUT", "invalid")

    def forbidden(*args, **kwargs):
        pytest.fail("Screening attempted external LLM call")

    monkeypatch.setattr("ai.llm.client.build_opener", forbidden)
    assert post(client, token, payload).status_code == 200
