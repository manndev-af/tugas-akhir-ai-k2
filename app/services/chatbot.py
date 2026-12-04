"""Optional assistant boundary. Never receives questionnaire or screening context."""

from pathlib import Path

from ai.rag.pipeline import answer_question
from ai.rag.retriever import LocalRetriever


def answer(question: str) -> dict:
    index = Path(__file__).resolve().parents[2] / "ai/rag/storage/index.json"
    return answer_question(question, retriever=LocalRetriever(index))
