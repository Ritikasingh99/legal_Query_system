from sqlalchemy.orm import Session
from .models.legal_section import LegalSection


def get_sections_by_keywords(db: Session, keywords: str):
    # naive implementation: filter by keywords text
    return db.query(LegalSection).filter(LegalSection.keywords.ilike(f"%{keywords}%")).all()
