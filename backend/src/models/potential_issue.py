from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
import uuid
from ..database import Base

class PotentialIssue(Base):
    __tablename__ = "potential_issues"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    contract_id = Column(UUID(as_uuid=True), ForeignKey("contracts.id"))
    issue_type = Column(String(100), nullable=False)
    description = Column(String, nullable=False)
    severity_level = Column(String(20), nullable=False)
