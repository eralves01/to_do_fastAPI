from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from configs.settings import settings

engine = create_engine(
    settings.DATABASE_URL, 
    echo=settings.DEBUG,
    future=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_session():
    with SessionLocal() as session:
        yield session
