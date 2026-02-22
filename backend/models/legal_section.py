from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.dialects.postgresql import ARRAY, FLOAT
from ..database import Base

class LegalSection(Base):
    __tablename__ = "legal_sections"

    id = Column(Integer, primary_key=True, index=True)
    act_name = Column(String, index=True)
    section_number = Column(String, index=True)
    explanation = Column(Text)
    punishment = Column(Text, nullable=True)
    keywords = Column(Text, nullable=True)  # optional field to store terms for simple search
    # store embedding as an array of floats (requires PostgreSQL with pgvector or native array)
    embedding = Column(ARRAY(FLOAT), nullable=True)
