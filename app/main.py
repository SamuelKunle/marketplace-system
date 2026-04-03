from fastapi import FastAPI
from app.api.routes import health, listings

app = FastAPI(
    title="Marketplace System",
    version="0.1.0",
    description="Listings API demo — in-memory store, good for local runs and tests.",
)

app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(listings.router, prefix="/api/v1/listings", tags=["listings"])
