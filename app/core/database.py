from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from app.core.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

async def init_db():
    # En producción deberías usar Alembic para migraciones.
    # Por simplicidad en este scaffold, creamos las tablas al inicio.
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
