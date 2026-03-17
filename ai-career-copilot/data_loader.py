from pathlib import Path
from typing import List


def load_jobs() -> List[str]:
    """Load job descriptions from data/jobs.txt."""
    job_file = Path(__file__).resolve().parent / "data" / "jobs.txt"
    if not job_file.exists():
        raise FileNotFoundError(f"Job file not found: {job_file}")

    raw = job_file.read_text(encoding="utf-8").strip()
    lines = [line.strip() for line in raw.splitlines() if line.strip()]

    jobs: List[str] = []
    for line in lines:
        if line:
            jobs.append(line)
    return jobs


class EmbeddingProvider:
    """Encapsulates embedding generation using SentenceTransformers."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def encode(self, texts: List[str]) -> List[List[float]]:
        """Convert a list of texts into embedding vectors."""
        return self.model.encode(texts, show_progress_bar=False, convert_to_numpy=True)
