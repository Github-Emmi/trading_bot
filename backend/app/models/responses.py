"""Request/Response DTOs"""

from typing import Optional
from pydantic import BaseModel, Field, validator


class CreateOrderRequest(BaseModel):
    """Request model for creating an order"""

    symbol: str = Field(..., description="Trading pair (e.g., BTCUSDT)")
    side: str = Field(..., description="Order side: BUY or SELL")
    order_type: str = Field(..., description="Order type: MARKET or LIMIT")
    quantity: float = Field(..., gt=0, description="Order quantity")
    price: Optional[float] = Field(None, gt=0, description="Order price (required for LIMIT)")

    @validator("side")
    def validate_side(cls, v: str) -> str:
        if v.upper() not in ["BUY", "SELL"]:
            raise ValueError("side must be BUY or SELL")
        return v.upper()

    @validator("order_type")
    def validate_order_type(cls, v: str) -> str:
        if v.upper() not in ["MARKET", "LIMIT"]:
            raise ValueError("order_type must be MARKET or LIMIT")
        return v.upper()

    @validator("symbol")
    def validate_symbol(cls, v: str) -> str:
        return v.upper()

    @validator("price")
    def validate_price(cls, v: Optional[float], values: dict) -> Optional[float]:
        if values.get("order_type") == "LIMIT" and v is None:
            raise ValueError("price is required for LIMIT orders")
        return v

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


class OrderResponse(BaseModel):
    """Response model for order operations"""

    symbol: str
    order_id: int
    client_order_id: str
    side: str
    order_type: str
    quantity: float
    price: Optional[float]
    executed_qty: float
    avg_price: Optional[float]
    status: str
    timestamp: int

    class Config:
        json_schema_extra = {
            "example": {
                "symbol": "BTCUSDT",
                "order_id": 123456,
                "client_order_id": "abc123",
                "side": "BUY",
                "order_type": "LIMIT",
                "quantity": 0.001,
                "price": 45000.0,
                "executed_qty": 0.001,
                "avg_price": 45000.0,
                "status": "FILLED",
                "timestamp": 1645123456789,
            }
        }


class PositionResponse(BaseModel):
    """Response model for position information"""

    symbol: str
    position_amt: float
    entry_price: float
    mark_price: float
    liquidation_price: Optional[float]
    leverage: int
    max_notional: float
    unrealized_profit: float
    unrealized_profit_pct: float

    class Config:
        json_schema_extra = {
            "example": {
                "symbol": "BTCUSDT",
                "position_amt": 0.001,
                "entry_price": 45000.0,
                "mark_price": 46000.0,
                "liquidation_price": 10000.0,
                "leverage": 10,
                "max_notional": 1000000.0,
                "unrealized_profit": 100.0,
                "unrealized_profit_pct": 0.22,
            }
        }


class AccountResponse(BaseModel):
    """Response model for account information"""

    total_wallet_balance: float
    total_unrealized_profit: float
    total_margin_balance: float
    available_balance: float
    positions: list[PositionResponse]

    class Config:
        json_schema_extra = {
            "example": {
                "total_wallet_balance": 10000.0,
                "total_unrealized_profit": 500.0,
                "total_margin_balance": 10500.0,
                "available_balance": 9000.0,
                "positions": [],
            }
        }


class OrderHistoryResponse(BaseModel):
    """Response model for order history"""

    symbol: str
    orders: list[OrderResponse]
    total_count: int

    class Config:
        json_schema_extra = {
            "example": {
                "symbol": "BTCUSDT",
                "orders": [],
                "total_count": 0,
            }
        }
