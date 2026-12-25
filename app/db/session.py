from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.settings import SettingsDataBase


class SessionEngine:
    DATABASE_URL = f"postgresql+psycopg://postgres:{SettingsDataBase.DB_PASSWORD}@127.0.0.1:8787/postgres"
    engine = create_engine(url=DATABASE_URL, echo=SettingsDataBase.ECHO_SQL)
    SessionLocal = sessionmaker(bind=engine)