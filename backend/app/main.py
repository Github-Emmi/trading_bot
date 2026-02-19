"""FastAPI application factory"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import orders, account, health
from app.config import get_settings
from app.logger import setup_logging, get_logger
from app.middleware.error_handler import ErrorHandlerMiddleware

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager
    
    Args:
        app: FastAPI application instance
    """
    # Startup
    logger.info("Starting Trading Bot API...")
    setup_logging()
    logger.info("Trading Bot API started successfully")
    
    yield
    
    # Shutdown
    logger.info("Shutting down Trading Bot API...")
    logger.info("Trading Bot API shut down successfully")


def create_app() -> FastAPI:
    """Create and configure FastAPI application
    
    Returns:
        Configured FastAPI application
    """
    settings = get_settings()
    
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="Production-ready Binance Futures Trading Bot API",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
        lifespan=lifespan,
    )
    
    # Add middleware
    app.add_middleware(ErrorHandlerMiddleware)
    
    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:3000",
            "http://localhost:8000",
            "https://*.vercel.app",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Include routers
    app.include_router(health.router)
    app.include_router(orders.router)
    app.include_router(account.router)
    
    # Root endpoint
    @app.get("/")
    async def root():
        """API root endpoint"""
        return {
            "message": "Trading Bot API",
            "version": settings.app_version,
            "environment": settings.environment,
            "docs": "/api/docs",
        }
    
    return app


# Create application instance
app = create_app()
