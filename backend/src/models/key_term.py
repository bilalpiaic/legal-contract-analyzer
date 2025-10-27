from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid
from ..database import Base

class KeyTerm(Base):
    __tablename__ = "key_terms"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    contract_id = Column(UUID(as_uuid=True), ForeignKey("contracts.id"))
    term_type = Column(String(50), nullable=False)
    value = Column(String, nullable=False)
    location_start = Column(Integer)
    location_end = Column(Integer)
