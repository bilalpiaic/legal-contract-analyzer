from sqlalchemy import Column, String, LargeBinary, DateTime, func
from sqlalchemy.dialects.postgresql import UUID
import uuid
from ..database import Base

class Contract(Base):
    __tablename__ = "contracts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    file_name = Column(String(255), nullable=False)
    file_content = Column(LargeBinary, nullable=False)
    format = Column(String(10), nullable=False)
    status = Column(String(20), nullable=False, default="pending")
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())
