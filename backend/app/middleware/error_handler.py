"""Error handling middleware"""

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

from app.exceptions import (
    TradingBotException,
    ValidationException,
    BinanceAPIException,
)
from app.logger import get_logger

logger = get_logger(__name__)


class ErrorHandlerMiddleware(BaseHTTPMiddleware):
    """Middleware for handling exceptions"""

    async def dispatch(self, request: Request, call_next):
        """Handle request and catch exceptions
        
        Args:
            request: HTTP request
            call_next: Next middleware/route
            
        Returns:
            Response or error response
        """
        try:
            response = await call_next(request)
            return response

        except ValidationException as e:
            logger.warning(
                f"Validation error",
                extra={"extra_fields": {"error": str(e), "path": request.url.path}},
            )
            return JSONResponse(
                status_code=400,
                content={
                    "error": "Validation Error",
                    "message": str(e),
                    "status": "failed",
                },
            )

        except BinanceAPIException as e:
            logger.error(
                f"Binance API error",
                extra={
                    "extra_fields": {
                        "error": e.message,
                        "code": e.code,
                        "path": request.url.path,
                    }
                },
            )
            return JSONResponse(
                status_code=500,
                content={
                    "error": "Binance API Error",
                    "message": e.message,
                    "code": e.code,
                    "status": "failed",
                },
            )

        except TradingBotException as e:
            logger.error(
                f"Trading bot error",
                extra={"extra_fields": {"error": str(e), "path": request.url.path}},
            )
            return JSONResponse(
                status_code=500,
                content={
                    "error": "Trading Bot Error",
                    "message": str(e),
                    "status": "failed",
                },
            )

        except Exception as e:
            logger.error(
                f"Unexpected error",
                extra={
                    "extra_fields": {
                        "error": str(e),
                        "type": type(e).__name__,
                        "path": request.url.path,
                    }
                },
            )
            return JSONResponse(
                status_code=500,
                content={
                    "error": "Internal Server Error",
                    "message": "An unexpected error occurred",
                    "status": "failed",
                },
            )


async def error_handler_middleware(request: Request, call_next):
    """Error handling middleware function"""
    middleware = ErrorHandlerMiddleware(call_next)
    return await middleware.dispatch(request, call_next)
