from fastapi import FastAPI

from src.api.routes import router


app = FastAPI(
    title="Medical RAG Assistant",
    version="1.0.0",
)

app.include_router(router)