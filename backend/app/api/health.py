"""Health check routes"""

from fastapi import APIRouter, Depends

from app.config import Settings, get_settings
from app.infrastructure.binance_client import BinanceClient
from app.logger import get_logger

logger = get_logger(__name__)

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check() -> dict:
    """API health check endpoint
    
    Returns:
        Health status
    """
    return {
        "status": "healthy",
        "message": "Trading Bot API is running",
    }


@router.get("/health/binance")
async def health_check_binance(
    settings: Settings = Depends(get_settings),
) -> dict:
    """Binance API health check
    
    Args:
        settings: Application settings
        
    Returns:
        Binance health status
    """
    async with BinanceClient(settings) as client:
        is_healthy = await client.health_check()

    return {
        "status": "healthy" if is_healthy else "unhealthy",
        "binance": "connected" if is_healthy else "disconnected",
        "environment": settings.environment,
    }


@router.get("/readiness")
async def readiness_probe(
    settings: Settings = Depends(get_settings),
) -> dict:
    """Kubernetes readiness probe
    
    Args:
        settings: Application settings
        
    Returns:
        Readiness status
    """
    async with BinanceClient(settings) as client:
        is_ready = await client.health_check()

    if not is_ready:
        return {"ready": False, "reason": "Binance API unavailable"}

    return {
        "ready": True,
        "environment": settings.environment,
    }
