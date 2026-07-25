from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.api import api_router
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.db.mongo import connect_to_mongo, close_mongo_connection

settings = get_settings()
configure_logging()

app = FastAPI(title="MeetMind AI", version="0.1.0", description="Intelligent business copilot backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")


@app.on_event("startup")
async def startup_event() -> None:
    try:
        await connect_to_mongo()
    except Exception as exc:  # pragma: no cover - defensive startup handling
        app.state.startup_error = str(exc)


@app.on_event("shutdown")
async def shutdown_event() -> None:
    try:
        await close_mongo_connection()
    except Exception:  # pragma: no cover - defensive cleanup
        pass


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "meetmind-ai"}
