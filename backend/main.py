"""
FastAPI application main module.
"""
from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware

from backend.core.settings import get_settings
from backend.core.logging import configure_logging
from backend.core.database import create_tables
from backend.core.redis import redis_client

# Configure logging
configure_logging()
settings = get_settings()

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Backend API with FastAPI, SQLAlchemy, and Alembic",
    debug=settings.DEBUG,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create placeholder routers
api_router = APIRouter(prefix="/api/v1")

# Health check endpoint
@api_router.get("/health")
async def health_check():
    """
    Health check endpoint.
    """
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION
    }

# Placeholder routes for the main entities
@api_router.get("/listings")
async def get_listings():
    """Get listings (placeholder)"""
    return {"message": "Listings endpoint - not implemented yet"}

@api_router.get("/trades")
async def get_trades():
    """Get trades (placeholder)"""
    return {"message": "Trades endpoint - not implemented yet"}

@api_router.get("/portfolios")
async def get_portfolios():
    """Get portfolios (placeholder)"""
    return {"message": "Portfolios endpoint - not implemented yet"}

@api_router.get("/price-snapshots")
async def get_price_snapshots():
    """Get price snapshots (placeholder)"""
    return {"message": "Price snapshots endpoint - not implemented yet"}

@api_router.get("/market-history")
async def get_market_history():
    """Get market history (placeholder)"""
    return {"message": "Market history endpoint - not implemented yet"}

@api_router.get("/grade-scores")
async def get_grade_scores():
    """Get grade scores (placeholder)"""
    return {"message": "Grade scores endpoint - not implemented yet"}

# Include API router
app.include_router(api_router)

# Startup event
@app.on_event("startup")
async def startup_event():
    """
    Startup event handler.
    """
    # Create database tables
    create_tables()
    
    # Initialize Redis client
    await redis_client.connect()

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """
    Shutdown event handler.
    """
    # Disconnect Redis client
    await redis_client.disconnect()

# Root endpoint
@app.get("/")
async def root():
    """
    Root endpoint.
    """
    return {
        "message": "Welcome to the Backend API",
        "docs": "/docs",
        "health": "/api/v1/health"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )