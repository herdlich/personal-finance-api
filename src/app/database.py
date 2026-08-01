from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from collections.abc import Generator
from pathlib import Path
from dotenv import load_dotenv
import os

PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_ROOT / ".env")
load_dotenv("DATABASE_URL")

database_url = os.getenv("DATABASE_URL")
if not database_url:
    raise RuntimeError("No found DATABASE_URL in .env")


class Base(DeclarativeBase):
    pass


engine = create_engine(database_url)

SessionFactory = sessionmaker(bind=engine)


def get_session() -> Generator[sessionmaker, None, None]:
    session = SessionFactory()

    try:
        yield session
    finally:
        session.close()
