"""Order management service"""

from typing import Optional

from app.exceptions import (
    ValidationException,
    BinanceAPIException,
    InvalidOrderException,
)
from app.infrastructure.binance_client import BinanceClient
from app.logger import get_logger
from app.models.domain import Order, OrderType, OrderSide

logger = get_logger(__name__)


class OrderService:
    """Service for managing trading orders"""

    def __init__(self, binance_client: BinanceClient):
        """Initialize order service
        
        Args:
            binance_client: Binance API client
        """
        self.binance_client = binance_client

    async def create_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
    ) -> Order:
        """Create a new order
        
        Args:
            symbol: Trading pair (e.g., BTCUSDT)
            side: BUY or SELL
            order_type: MARKET or LIMIT
            quantity: Order quantity
            price: Price (required for LIMIT orders)
            
        Returns:
            Created order
            
        Raises:
            ValidationException: Invalid input
            BinanceAPIException: Order creation failed
        """
        # Validate inputs
        self._validate_order_input(symbol, side, order_type, quantity, price)

        logger.info(
            f"Creating order",
            extra={
                "extra_fields": {
                    "symbol": symbol,
                    "side": side,
                    "order_type": order_type,
                    "quantity": quantity,
                    "price": price,
                }
            },
        )

        try:
            order = await self.binance_client.create_order(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price,
            )

            logger.info(
                f"Order created successfully",
                extra={"extra_fields": {"order_id": order.order_id, "symbol": symbol}},
            )

            return order

        except BinanceAPIException as e:
            logger.error(
                f"Order creation failed",
                extra={"extra_fields": {"error": e.message, "code": e.code}},
            )
            raise

    async def cancel_order(self, symbol: str, order_id: int) -> Order:
        """Cancel an open order
        
        Args:
            symbol: Trading pair
            order_id: Order ID
            
        Returns:
            Canceled order
            
        Raises:
            BinanceAPIException: Cancel operation failed
        """
        logger.info(
            f"Canceling order",
            extra={"extra_fields": {"symbol": symbol, "order_id": order_id}},
        )

        try:
            order = await self.binance_client.cancel_order(symbol, order_id)

            logger.info(
                f"Order canceled successfully",
                extra={"extra_fields": {"order_id": order_id, "symbol": symbol}},
            )

            return order

        except BinanceAPIException as e:
            logger.error(
                f"Order cancellation failed",
                extra={"extra_fields": {"error": e.message, "order_id": order_id}},
            )
            raise

    async def get_order(self, symbol: str, order_id: int) -> Order:
        """Get order details
        
        Args:
            symbol: Trading pair
            order_id: Order ID
            
        Returns:
            Order details
        """
        return await self.binance_client.get_order(symbol, order_id)

    async def get_open_orders(self, symbol: Optional[str] = None) -> list[Order]:
        """Get all open orders
        
        Args:
            symbol: Optional symbol filter
            
        Returns:
            List of open orders
        """
        return await self.binance_client.get_open_orders(symbol)

    async def get_order_history(
        self,
        symbol: str,
        limit: int = 100,
        offset: int = 0,
    ) -> list[Order]:
        """Get order history
        
        Args:
            symbol: Trading pair
            limit: Number of orders to return
            offset: Pagination offset
            
        Returns:
            List of historical orders
        """
        return await self.binance_client.get_all_orders(symbol, limit, offset)

    @staticmethod
    def _validate_order_input(
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
    ) -> None:
        """Validate order input parameters
        
        Raises:
            ValidationException: Invalid parameters
        """
        # Validate symbol
        if not symbol or not isinstance(symbol, str):
            raise ValidationException("Symbol must be a non-empty string")

        # Validate side
        if side.upper() not in ["BUY", "SELL"]:
            raise ValidationException("Side must be BUY or SELL")

        # Validate order type
        if order_type.upper() not in ["MARKET", "LIMIT"]:
            raise ValidationException("Order type must be MARKET or LIMIT")

        # Validate quantity
        if quantity <= 0:
            raise ValidationException("Quantity must be greater than 0")

        # Validate price for LIMIT orders
        if order_type.upper() == "LIMIT":
            if price is None or price <= 0:
                raise ValidationException("Price required and must be > 0 for LIMIT orders")
