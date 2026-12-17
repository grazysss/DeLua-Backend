from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from .config import DATABASE_URL

# Ajusta a URL para utilizar o driver psycopg2
url = DATABASE_URL

if url.startswith("postgresql+psycopg://"):
    url = url.replace(
        "postgresql+psycopg://",
        "postgresql+psycopg2://",
        1
    )
elif url.startswith("postgres://"):
    url = url.replace(
        "postgres://",
        "postgresql+psycopg2://",
        1
    )