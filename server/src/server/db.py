from contextlib import asynccontextmanager
from typing import Annotated

from sqlmodel import create_engine, Session
from fastapi import Request, Depends

from server.config import get_settings

settings = get_settings()

@asynccontextmanager
async def open_db():
    engine = create_engine(settings.database_url.get_secret_value(), pool_pre_ping=True)

    try:
        yield engine
    finally:
        engine.dispose()

def get_db(request: Request):
    with Session(request.app.state.db) as session:
        yield session

DB = Annotated[Session, Depends(get_db)]