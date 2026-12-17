from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from .config import DATABASE_URL

url = DATABASE_URL

if url.startswith("postgres://"):
    url = url.replace("postgres://", "postgresql+psycopg2://", 1)

elif url.startswith("postgresql+psycopg://"):
    url = url.replace(
        "postgresql+psycopg://",
        "postgresql+psycopg2://",
        1
    )

elif url.startswith("postgresql://"):
    url = url.replace(
        "postgresql://",
        "postgresql+psycopg2://",
        1
    )

engine = create_engine(url, pool_pre_ping=True)


def get_db():
    """Abre uma sessão por pedido e a fecha no fim."""
    with Session(engine) as db:
        yield db
