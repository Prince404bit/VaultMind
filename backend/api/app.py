from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from database.init_db import init_db
from backend.api import documents, chat, health, sources, stream
from backend.api.rate_limiter import rate_limit_middleware

app = FastAPI(title="PrivacyGPT", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(BaseHTTPMiddleware, dispatch=rate_limit_middleware)

@app.on_event("startup")
def startup():
    init_db()

app.include_router(health.router)
app.include_router(documents.router)
app.include_router(chat.router)
app.include_router(sources.router)
app.include_router(stream.router)
