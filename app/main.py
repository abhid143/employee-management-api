from fastapi import FastAPI
from app.db.session import engine
from app.db.base import Base
from app.api.v1.api import api_router

from app.models import user, employee  # noqa

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Habot Employee API")

app.include_router(api_router, prefix="/api/v1")
