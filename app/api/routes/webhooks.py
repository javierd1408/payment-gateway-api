import asyncio
import random
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.api.dependencies import get_db
from app.schemas.payment import WebhookSimulatorRequest
from app.models.payment import Payment, PaymentStatus

router = APIRouter()

@router.post("/simulator")
async def simulate_webhook(
    request: WebhookSimulatorRequest,
    db: AsyncSession = Depends(get_db)
):
    # Simula la latencia de respuesta de un banco real (2 segundos)
    await asyncio.sleep(2)
    
    query = select(Payment).where(Payment.id == request.payment_id)
    result = await db.execute(query)
    payment = result.scalar_one_or_none()
    
    if not payment:
        raise HTTPException(status_code=404, detail="Pago no encontrado")
        
    if payment.status != PaymentStatus.PENDING:
        return {"message": "El pago ya fue procesado", "status": payment.status}
        
    # Simulación: 80% éxito (fondos suficientes), 20% fallo (fondos insuficientes)
    success = random.random() < 0.8
    
    payment.status = PaymentStatus.COMPLETED if success else PaymentStatus.FAILED
    
    await db.commit()
    await db.refresh(payment)
    
    return {
        "message": "Webhook procesado",
        "payment_id": payment.id,
        "new_status": payment.status,
        "detail": "Fondos suficientes" if success else "Fondos insuficientes"
    }
