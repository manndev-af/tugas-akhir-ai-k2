import os
from pathlib import Path
from urllib.parse import urlsplit


def chunk_text(text: str, size=800, overlap=100) -> list[str]:
    """Bounded overlapping character chunks; preserve source metadata outside this function."""
    if not isinstance(text, str) or not isinstance(size, int) or not isinstance(overlap, int):
        raise ValueError("Text and integer chunk parameters required.")
    if not 0 <= overlap < size <= 4000:
        raise ValueError("Require 0 <= overlap < size <= 4000.")
    chunks = []
    start = 0
    while start < len(text):
        chunk = text[start : start + size].strip()
        if chunk:
            chunks.append(chunk)
        if start + size >= len(text):
            break
        start += size - overlap
    return chunks


"""Load reviewed public Markdown only; no URL fetching, PDFs, student data or symlinks."""


CATEGORIES = ("mental_wellbeing", "student_support", "campus_services", "faq")


def load_documents(root):
    root = Path(root).resolve()
    records = []
    for category in CATEGORIES:
        for file in sorted((root / category).rglob("*.md")):
            if file.is_symlink() or not file.resolve().is_relative_to(root):
                raise ValueError("Knowledge document must remain inside knowledge base.")
            if file.stat().st_size > 100_000:
                raise ValueError("Knowledge document exceeds 100 KB.")
            header, separator, text = file.read_text(encoding="utf-8").partition("\n\n")
            metadata = dict(line.split(": ", 1) for line in header.splitlines() if ": " in line)
            if not separator or metadata.get("review_status") != "approved":
                raise ValueError("Knowledge document needs reviewed metadata.")
            if metadata.get("privacy") != "public" or not metadata.get("reviewed_by", "").strip():
                raise ValueError("Only public documents with named human review are allowed.")
            source = metadata.get("source", "")
            url = urlsplit(source)
            if url.scheme != "https" or not url.hostname or url.username or url.password:
                raise ValueError("Document needs an actual HTTPS source.")
            for index, chunk in enumerate(chunk_text(text)):
                records.append(
                    {
                        "id": f"{file.relative_to(root).as_posix()}:{index}",
                        "text": chunk,
                        "source": source,
                        "title": metadata.get("title", file.stem),
                        "review_status": "approved",
                        "privacy": "public",
                    }
                )
    return records


def main():
    if os.getenv("RAG_ENABLED", "false").lower() not in ("true", "1"):
        raise SystemExit("RAG is disabled. Review docs/guides/assistant.md before enabling.")
    from ai.rag.ingest import load_documents
    from ai.rag.retriever import save_store

    records = load_documents(Path(__file__).resolve().parents[2] / "data/knowledge_base")
    if not records:
        raise SystemExit("No approved public knowledge documents. Index was not created.")
    save_store(records, Path(__file__).resolve().parents[2] / "ai/rag/storage/index.json")
    print(f"Indexed {len(records)} reviewed public chunks locally.")


if __name__ == "__main__":
    main()
