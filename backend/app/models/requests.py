"""Request models for API endpoints"""

from typing import Optional
from pydantic import BaseModel, Field


class CreateOrderRequest(BaseModel):
    """Request model for creating an order"""

    symbol: str = Field(..., description="Trading pair (e.g., BTCUSDT)")
    side: str = Field(..., description="Order side: BUY or SELL")
    order_type: str = Field(..., description="Order type: MARKET or LIMIT")
    quantity: float = Field(..., gt=0, description="Order quantity")
    price: Optional[float] = Field(None, gt=0, description="Order price (required for LIMIT)")

    class Config:
        json_schema_extra = {
            "example": {
                "symbol": "BTCUSDT",
                "side": "BUY",
                "order_type": "LIMIT",
                "quantity": 0.001,
                "price": 45000.0,
            }
        }


class CancelOrderRequest(BaseModel):
    """Request model for canceling an order"""

    symbol: str = Field(..., description="Trading pair")
    order_id: int = Field(..., description="Order ID to cancel")

    class Config:
        json_schema_extra = {"example": {"symbol": "BTCUSDT", "order_id": 123456}}
