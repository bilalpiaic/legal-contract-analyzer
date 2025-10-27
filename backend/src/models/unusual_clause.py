from sqlalchemy import Column, String, Float, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid
from ..database import Base

class UnusualClause(Base):
    __tablename__ = "unusual_clauses"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    contract_id = Column(UUID(as_uuid=True), ForeignKey("contracts.id"))
    clause_text = Column(String, nullable=False)
    deviation_score = Column(Float, nullable=False)
    explanation = Column(String, nullable=False)
