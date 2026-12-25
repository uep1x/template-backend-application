from fastapi import FastAPI
from fastapi.routing import asynccontextmanager

from app.api import api
from app.db.session import SessionEngine
from app.models.models import Base


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=SessionEngine.engine)
    yield

app = FastAPI(lifespan=lifespan, redoc_url=None)

app.include_router(api.router, prefix="/api")