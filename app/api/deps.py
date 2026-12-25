from sqlalchemy.orm import Session

from app.db.session import SessionEngine


async def get_db():
    db: Session = SessionEngine.SessionLocal()
    try:
        yield db
    finally:
        db.close()