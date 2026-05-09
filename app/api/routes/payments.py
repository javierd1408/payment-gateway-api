from fastapi import APIRouter, Depends, Header, HTTPException, status, Response
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.exc import IntegrityError
from typing import Annotated
from app.api.dependencies import get_db
from app.schemas.payment import PaymentCreate, PaymentResponse
from app.models.payment import Payment
from app.core.security import hash_data

router = APIRouter()

@router.post("/", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
async def create_payment(
    payment_in: PaymentCreate,
    response: Response,
    idempotency_key: Annotated[str, Header(..., alias="Idempotency-Key", description="Clave única para evitar pagos duplicados")],
    db: AsyncSession = Depends(get_db)
):
    # Verificamos si ya existe la llave de idempotencia
    query = select(Payment).where(Payment.idempotency_key == idempotency_key)
    result = await db.execute(query)
    existing_payment = result.scalar_one_or_none()

    if existing_payment:
        # Devuelve 200 OK con el registro existente (sobrescribimos el 201 por defecto)
        response.status_code = status.HTTP_200_OK
        return existing_payment

    # Si no existe, procedemos a crear
    hashed_card = hash_data(payment_in.payment_method)
    
    new_payment = Payment(
        amount=payment_in.amount,
        currency=payment_in.currency,
        idempotency_key=idempotency_key,
        payment_method_hashed=hashed_card,
        description=payment_in.description
    )
    
    db.add(new_payment)
    try:
        await db.commit()
        await db.refresh(new_payment)
    except IntegrityError:
        # En caso de condición de carrera si dos peticiones entran al mismo tiempo
        await db.rollback()
        query = select(Payment).where(Payment.idempotency_key == idempotency_key)
        result = await db.execute(query)
        existing_payment = result.scalar_one_or_none()
        if existing_payment:
             response.status_code = status.HTTP_200_OK
             return existing_payment
        raise HTTPException(status_code=500, detail="Error en la base de datos")

    return new_payment

@router.get("/{payment_id}", response_model=PaymentResponse)
async def get_payment(
    payment_id: str,
    db: AsyncSession = Depends(get_db)
):
    query = select(Payment).where(Payment.id == payment_id)
    result = await db.execute(query)
    payment = result.scalar_one_or_none()
    
    if not payment:
        raise HTTPException(status_code=404, detail="Pago no encontrado")
        
    return payment
