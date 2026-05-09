from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from uuid import UUID
from app.models.payment import PaymentStatus

class PaymentBase(BaseModel):
    amount: float = Field(..., gt=0, description="Monto del pago")
    currency: str = Field(..., min_length=3, max_length=3, description="Moneda (ej. USD, EUR)")
    description: Optional[str] = Field(None, description="Descripción del pago")

class PaymentCreate(PaymentBase):
    payment_method: str = Field(..., min_length=16, description="Número de tarjeta simulado")

class PaymentResponse(PaymentBase):
    id: UUID
    reference_id: str
    status: PaymentStatus
    idempotency_key: str

    model_config = ConfigDict(from_attributes=True)

class WebhookSimulatorRequest(BaseModel):
    payment_id: UUID = Field(..., description="ID del pago a simular")
