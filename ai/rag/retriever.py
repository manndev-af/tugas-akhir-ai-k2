import json
from pathlib import Path
from urllib.parse import urlsplit

import numpy as np
from sklearn.feature_extraction.text import HashingVectorizer

"""Local non-neural sparse embeddings; no downloads, fit stage or provider calls."""


DIMENSIONS = 512


def embed_texts(texts):
    if not texts or any(not isinstance(text, str) or not text.strip() for text in texts):
        raise ValueError("Embeddings require nonempty texts.")
    return (
        HashingVectorizer(n_features=DIMENSIONS, alternate_sign=False, norm="l2")
        .transform(texts)
        .toarray()
    )


"""Small local JSON store and cosine retrieval; replace via same search(question) interface."""


def validate_records(records):
    if not isinstance(records, list) or not 0 < len(records) <= 2000:
        raise ValueError("Store requires 1–2000 reviewed chunks.")
    for row in records:
        if (
            not isinstance(row, dict)
            or row.get("privacy") != "public"
            or row.get("review_status") != "approved"
        ):
            raise ValueError("Only reviewed public records may enter vector storage.")
        for field in ("id", "text", "source", "title"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ValueError("Incomplete source record.")
        if len(row["text"]) > 4000:
            raise ValueError("Chunk too long.")
        url = urlsplit(row["source"])
        if url.scheme != "https" or not url.hostname or url.username or url.password:
            raise ValueError("Invalid source URL.")


def save_store(records, path, embedder=embed_texts):
    validate_records(records)
    vectors = np.asarray(embedder([row["text"] for row in records]), dtype=float)
    if vectors.ndim != 2 or vectors.shape[0] != len(records) or not np.isfinite(vectors).all():
        raise ValueError("Invalid document embeddings.")
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Atomic replacement; JSON avoids loading executable pickle from a vector store.
    temporary = destination.with_suffix(".tmp")
    temporary.write_text(
        json.dumps({"records": records, "vectors": vectors.tolist()}), encoding="utf-8"
    )
    temporary.replace(destination)


class LocalRetriever:
    def __init__(self, path, embedder=embed_texts):
        self.path = Path(path)
        self.embedder = embedder

    def search(self, question, limit=3, min_score=0.2):
        if not 1 <= limit <= 5 or not 0 < min_score <= 1:
            raise ValueError("Invalid retrieval bounds.")
        if self.path.stat().st_size > 50_000_000:
            raise ValueError("Store too large.")
        payload = json.loads(self.path.read_text(encoding="utf-8"))
        records = payload["records"]
        validate_records(records)
        vectors = np.asarray(payload["vectors"], dtype=float)
        query = np.asarray(self.embedder([question]), dtype=float)
        if vectors.shape != (len(records), query.shape[1]) or query.shape[0] != 1:
            raise ValueError("Embedding dimensions differ; rebuild index.")
        if not np.isfinite(vectors).all() or not np.isfinite(query).all():
            raise ValueError("Non-finite embeddings.")
        norms = np.linalg.norm(vectors, axis=1) * np.linalg.norm(query[0])
        scores = np.divide(vectors @ query[0], norms, out=np.zeros(len(records)), where=norms > 0)
        order = np.argsort(-scores, kind="stable")[:limit]
        return [records[i] | {"score": float(scores[i])} for i in order if scores[i] >= min_score]
