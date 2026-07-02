from fastapi import FastAPI
from src.api.routes import (
    ask_router,
    health_router,
)
from contextlib import asynccontextmanager
from .lifecycle import initialize_resources

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_resources()
    yield

    # shutdown happens here later

app = FastAPI(
    title="Medical RAG Assistant",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(health_router)
app.include_router(ask_router)
