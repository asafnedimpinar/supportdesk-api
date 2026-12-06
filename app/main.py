from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy import text

from .database import Base, engine
from .routers.tickets import router as tickets_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="SupportDesk API",
    description=(
        "A lightweight IT support ticket management API. "
        "Create, filter, update, and track support requests."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(tickets_router)


@app.get("/", tags=["Health"])
def root():
    return {
        "name": "SupportDesk API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health", tags=["Health"])
def health_check():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"status": "healthy", "database": "connected"}
