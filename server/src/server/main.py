from contextlib import asynccontextmanager

from fastapi import FastAPI

from server.db import open_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with (
        open_db as engine
    ):
        app.state.db = engine