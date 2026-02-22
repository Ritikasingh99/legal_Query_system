from typing import List, Dict, Tuple

from sqlalchemy.orm import Session
from sentence_transformers import SentenceTransformer
from .database import SessionLocal
from .models.legal_section import LegalSection
from numpy import dot
from numpy.linalg import norm

# load a local embedding model once
tf_model = SentenceTransformer('all-MiniLM-L6-v2')


def get_embedding(text: str) -> List[float]:
    """Return a list of floats from a local transformer model."""
    emb = tf_model.encode(text)
    return emb.tolist()


def cosine_similarity(a: List[float], b: List[float]) -> float:
    return float(dot(a, b) / (norm(a) * norm(b)))

async def search_legal(query: str, limit: int = 5, threshold: float = 0.0) -> Dict:
    """Compute embedding for the query and return top matches from Postgres.

    ``limit`` controls the maximum number of records returned (default 5).
    ``threshold`` is the minimum cosine similarity score a record must
    have to be included; weaker matches are discarded.
    """
    emb = get_embedding(query)
    # naive in-memory similarity
    db: Session = SessionLocal()
    try:
        records = db.query(LegalSection).filter(LegalSection.embedding != None).all()
        scored: List[Tuple[LegalSection, float]] = []
        for rec in records:
            if rec.embedding:
                score = cosine_similarity(emb, rec.embedding)
                if score >= threshold:
                    scored.append((rec, score))
        scored.sort(key=lambda x: x[1], reverse=True)
        top = []
        # slice using the provided limit
        for rec, score in scored[:limit]:
            top.append({
                "act_name": rec.act_name,
                "section": rec.section_number,
                "explanation": rec.explanation,
                "punishment": rec.punishment,
                "score": score,
            })
        return {"query": query, "results": top}
    finally:
        db.close()
