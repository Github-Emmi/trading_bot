"""Domain models for trading system"""

from enum import Enum
from typing import Optional
from dataclasses import dataclass, field
from datetime import datetime


class OrderType(str, Enum):
    """Order type enumeration"""

    MARKET = "MARKET"
    LIMIT = "LIMIT"


class OrderSide(str, Enum):
    """Order side enumeration"""

    BUY = "BUY"
    SELL = "SELL"


class OrderStatus(str, Enum):
    """Order status enumeration"""

    NEW = "NEW"
    PARTIALLY_FILLED = "PARTIALLY_FILLED"
    FILLED = "FILLED"
    CANCELED = "CANCELED"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"


@dataclass
class Order:
    """Order domain model"""

    symbol: str
    order_id: int
    client_order_id: str
    side: OrderSide
    order_type: OrderType
    quantity: float
    price: Optional[float]
    executed_qty: float
    avg_price: Optional[float]
    status: OrderStatus
    timestamp: int
    created_at: datetime = field(default_factory=datetime.utcnow)

    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            "symbol": self.symbol,
            "order_id": self.order_id,
            "client_order_id": self.client_order_id,
            "side": self.side.value,
            "order_type": self.order_type.value,
            "quantity": self.quantity,
            "price": self.price,
            "executed_qty": self.executed_qty,
            "avg_price": self.avg_price,
            "status": self.status.value,
            "timestamp": self.timestamp,
            "created_at": self.created_at.isoformat(),
        }


@dataclass
class Position:
    """Position domain model"""

    symbol: str
    position_amt: float
    entry_price: float
    mark_price: float
    liquidation_price: Optional[float]
    leverage: int
    max_notional: float
    unrealized_profit: float
    unrealized_profit_pct: float

    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            "symbol": self.symbol,
            "position_amt": self.position_amt,
            "entry_price": self.entry_price,
            "mark_price": self.mark_price,
            "liquidation_price": self.liquidation_price,
            "leverage": self.leverage,
            "max_notional": self.max_notional,
            "unrealized_profit": self.unrealized_profit,
            "unrealized_profit_pct": self.unrealized_profit_pct,
        }


@dataclass
class Account:
    """Account domain model"""

    total_wallet_balance: float
    total_unrealized_profit: float
    total_margin_balance: float
    available_balance: float
    positions: list[Position] = field(default_factory=list)

    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            "total_wallet_balance": self.total_wallet_balance,
            "total_unrealized_profit": self.total_unrealized_profit,
            "total_margin_balance": self.total_margin_balance,
            "available_balance": self.available_balance,
            "positions": [p.to_dict() for p in self.positions],
        }
