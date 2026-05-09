import uuid
import enum
from sqlalchemy import Column, String, Float, Enum
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base

class PaymentStatus(str, enum.Enum):
    PENDING = "PENDING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

class Payment(Base):
    __tablename__ = "payments"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    reference_id = Column(String, unique=True, index=True, default=lambda: str(uuid.uuid4()))
    amount = Column(Float, nullable=False)
    currency = Column(String, nullable=False)
    status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING, nullable=False)
    idempotency_key = Column(String, unique=True, index=True, nullable=False)
    payment_method_hashed = Column(String, nullable=False)
    description = Column(String, nullable=True)
