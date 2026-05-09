from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def hash_data(data: str) -> str:
    """Genera un hash seguro para datos sensibles como números de tarjeta simulados."""
    return pwd_context.hash(data)

def verify_data(plain_data: str, hashed_data: str) -> bool:
    """Verifica si el dato plano coincide con su hash."""
    return pwd_context.verify(plain_data, hashed_data)
