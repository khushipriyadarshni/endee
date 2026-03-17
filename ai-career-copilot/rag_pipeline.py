from typing import List, Optional

import faiss
from sentence_transformers import SentenceTransformer

from data_loader import load_jobs


# Global state for the FAISS index and job texts.
_JOBS: List[str] = []
_INDEX: Optional[faiss.IndexFlatIP] = None
_EMBEDDINGS = None


def setup_db(embedding_model_name: str = "all-MiniLM-L6-v2") -> None:
    """Initialize the job database and FAISS index."""
    global _JOBS, _INDEX, _EMBEDDINGS

    _JOBS = load_jobs()
    if not _JOBS:
        _INDEX = None
        _EMBEDDINGS = None
        return

    embedder = SentenceTransformer(embedding_model_name)
    _EMBEDDINGS = embedder.encode(_JOBS, show_progress_bar=False, convert_to_numpy=True)

    dim = _EMBEDDINGS.shape[1]
    _INDEX = faiss.IndexFlatIP(dim)

    faiss.normalize_L2(_EMBEDDINGS)
    _INDEX.add(_EMBEDDINGS)


def search_jobs(query: str, top_k: int = 3) -> List[dict]:
    """Return top matching job entries for a query."""
    if _INDEX is None or _EMBEDDINGS is None or not _JOBS:
        return []

    embedder = SentenceTransformer("all-MiniLM-L6-v2")
    query_embedding = embedder.encode([query], show_progress_bar=False, convert_to_numpy=True)
    faiss.normalize_L2(query_embedding)

    k = min(5, len(_JOBS))
    distances, indices = _INDEX.search(query_embedding, k)

    results: List[dict] = []
    for idx, score in zip(indices[0], distances[0]):
        if 0 <= idx < len(_JOBS):
            text = _JOBS[idx].strip()
            title, *rest = text.split("-", 1)
            title = title.strip()
            skills = rest[0].strip() if rest else ""

            results.append({
                "title": title,
                "skills": skills,
                "score": float(score)
            })

# 🔥 fallback: if no results, return first few jobs
    if not results and _JOBS:
        for text in _JOBS[:3]:
            title, *rest = text.split("-", 1)
            results.append({
                "title": title.strip(),
                "skills": rest[0].strip() if rest else "",
                "score": 0.0
            })

    return results[:top_k]


def generate_answer(query: str, matches: List[dict]) -> str:
    """Build a simple rule-based analysis from matches."""
    if not matches:
        return "No matches found. Try a different query."

    normalized_query = query.lower()
    synonyms = {
        "ml": "machine learning",
        "ai": "artificial intelligence",
    }
    for key, value in synonyms.items():
        if key in normalized_query:
            normalized_query += " " + value

    top_roles = [m["title"] for m in matches]
    required_skills = set()
    for m in matches:
        for part in m.get("skills", "").split(","):
            required_skills.add(part.strip())
    required_skills = {s for s in required_skills if s}

    missing_skills = []
    for skill in sorted(required_skills):
        if skill.lower() not in normalized_query:
            missing_skills.append(skill)

    suggestions = []
    if "machine learning" in (s.lower() for s in missing_skills):
        suggestions.append("Learn core ML concepts (supervised, unsupervised learning)")
    if "nlp" in (s.lower() for s in missing_skills):
        suggestions.append("Explore NLP using HuggingFace and transformers")
    if "tensorflow" in (s.lower() for s in missing_skills):
        suggestions.append("Build deep learning models using TensorFlow or PyTorch")
    if not suggestions:
        suggestions.append("You are well aligned. Focus on projects and internships.")

    return (
        "Top Roles:\n"
        + "\n".join(f"- {r}" for r in top_roles)
        + "\n\nRequired Skills:\n"
        + "\n".join(f"- {s}" for s in sorted(required_skills))
        + "\n\nMissing Skills:\n"
        + "\n".join(f"- {s}" for s in missing_skills)
        + "\n\nSuggestions:\n"
        + "\n".join(f"- {s}" for s in suggestions)
    )
