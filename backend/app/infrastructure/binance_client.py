"""Binance API client wrapper with async support"""

import asyncio
import hashlib
import hmac
import json
import time
from typing import Any, Optional
from urllib.parse import urlencode

import httpx

from app.config import Settings
from app.exceptions import (
    BinanceAPIException,
    ConnectionException,
    TimeoutException,
    RateLimitException,
)
from app.logger import get_logger
from app.models.domain import (
    Order,
    OrderSide,
    OrderStatus,
    OrderType,
    Position,
    Account,
)

logger = get_logger(__name__)


class BinanceClient:
    """Async Binance Futures API client"""

    def __init__(self, settings: Settings):
        """Initialize Binance client
        
        Args:
            settings: Application settings
        """
        self.settings = settings
        self.base_url = settings.binance_base_url
        self.api_key = settings.binance_api_key
        self.secret_key = settings.binance_secret_key
        self._client: Optional[httpx.AsyncClient] = None
        self._request_count = 0
        self._request_time = time.time()

    async def __aenter__(self):
        """Context manager entry"""
        self._client = httpx.AsyncClient(
            timeout=httpx.Timeout(
                timeout=self.settings.binance_request_timeout,
                connect=self.settings.binance_connection_timeout,
            ),
            limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
        )
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        if self._client:
            await self._client.aclose()

    async def get_client(self) -> httpx.AsyncClient:
        """Get or create async HTTP client"""
        if self._client is None:
            self._client = httpx.AsyncClient(
                timeout=httpx.Timeout(
                    timeout=self.settings.binance_request_timeout,
                    connect=self.settings.binance_connection_timeout,
                ),
                limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
            )
        return self._client

    def _generate_signature(self, params: dict) -> str:
        """Generate HMAC SHA256 signature for request"""
        query_string = urlencode(params)
        return hmac.new(
            self.secret_key.encode(),
            query_string.encode(),
            hashlib.sha256,
        ).hexdigest()

    async def _request(
        self,
        method: str,
        endpoint: str,
        params: Optional[dict] = None,
        signed: bool = False,
    ) -> dict:
        """Make async HTTP request to Binance API
        
        Args:
            method: HTTP method (GET, POST, DELETE)
            endpoint: API endpoint
            params: Query/body parameters
            signed: Whether request needs HMAC signature
            
        Returns:
            Response JSON
            
        Raises:
            ConnectionException: Connection error
            TimeoutException: Request timeout
            BinanceAPIException: API error
            RateLimitException: Rate limit exceeded
        """
        client = await self.get_client()
        url = f"{self.base_url}{endpoint}"
        params = params or {}

        # Add timestamp
        params["timestamp"] = int(time.time() * 1000)

        # Sign request if required
        if signed:
            params["signature"] = self._generate_signature(params)

        headers = {"X-MBX-APIKEY": self.api_key}

        try:
            # Check rate limiting
            await self._check_rate_limit()

            logger.info(
                f"Binance API Request",
                extra={
                    "extra_fields": {
                        "method": method,
                        "endpoint": endpoint,
                        "params": {k: v for k, v in params.items() if k != "signature"},
                    }
                },
            )

            response = await client.request(
                method,
                url,
                params=params if method == "GET" else None,
                content=urlencode(params).encode() if method in ["POST", "DELETE"] else None,
                headers=headers,
            )

            response.raise_for_status()
            data = response.json()

            logger.info(
                f"Binance API Response Success",
                extra={"extra_fields": {"endpoint": endpoint, "status": response.status_code}},
            )

            return data

        except asyncio.TimeoutError as e:
            logger.error(f"Binance API Timeout: {str(e)}")
            raise TimeoutException(f"Request timeout for {endpoint}") from e

        except httpx.ConnectError as e:
            logger.error(f"Binance Connection Error: {str(e)}")
            raise ConnectionException(f"Connection error: {str(e)}") from e

        except httpx.HTTPStatusError as e:
            error_data = e.response.json()
            logger.error(
                f"Binance API Error",
                extra={
                    "extra_fields": {
                        "status_code": e.response.status_code,
                        "error_code": error_data.get("code"),
                        "error_message": error_data.get("msg"),
                    }
                },
            )

            # Handle rate limit
            if e.response.status_code == 429:
                raise RateLimitException("Rate limit exceeded") from e

            raise BinanceAPIException(
                message=error_data.get("msg", str(e)),
                code=error_data.get("code"),
                response=error_data,
            ) from e

        except Exception as e:
            logger.error(f"Binance API Unexpected Error: {str(e)}")
            raise BinanceAPIException(f"Unexpected error: {str(e)}") from e

    async def _check_rate_limit(self) -> None:
        """Check and enforce rate limiting"""
        current_time = time.time()
        time_elapsed = current_time - self._request_time

        if time_elapsed >= 60:
            # Reset counter every minute
            self._request_count = 0
            self._request_time = current_time
        else:
            if self._request_count >= self.settings.rate_limit_orders_per_minute:
                # Wait until next minute window
                wait_time = 60 - time_elapsed
                logger.warning(
                    f"Rate limit approaching, waiting {wait_time:.2f}s",
                    extra={"extra_fields": {"wait_time": wait_time}},
                )
                await asyncio.sleep(wait_time)
                self._request_count = 0
                self._request_time = time.time()

        self._request_count += 1

    async def create_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
    ) -> Order:
        """Create a futures order
        
        Args:
            symbol: Trading pair (e.g., BTCUSDT)
            side: BUY or SELL
            order_type: MARKET or LIMIT
            quantity: Order quantity
            price: Price (required for LIMIT orders)
            
        Returns:
            Order object
            
        Raises:
            BinanceAPIException: Order creation failed
        """
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT" and price:
            params["price"] = price
            params["timeInForce"] = "GTC"  # Good-Till-Cancel

        response = await self._request(
            method="POST",
            endpoint="/fapi/v1/order",
            params=params,
            signed=True,
        )

        return self._parse_order_response(response)

    async def cancel_order(self, symbol: str, order_id: int) -> Order:
        """Cancel an open order
        
        Args:
            symbol: Trading pair
            order_id: Order ID to cancel
            
        Returns:
            Canceled order object
        """
        params = {"symbol": symbol, "orderId": order_id}

        response = await self._request(
            method="DELETE",
            endpoint="/fapi/v1/order",
            params=params,
            signed=True,
        )

        return self._parse_order_response(response)

    async def get_order(self, symbol: str, order_id: int) -> Order:
        """Get order information
        
        Args:
            symbol: Trading pair
            order_id: Order ID
            
        Returns:
            Order object
        """
        params = {"symbol": symbol, "orderId": order_id}

        response = await self._request(
            method="GET",
            endpoint="/fapi/v1/order",
            params=params,
            signed=True,
        )

        return self._parse_order_response(response)

    async def get_all_orders(
        self,
        symbol: str,
        limit: int = 100,
        offset: int = 0,
    ) -> list[Order]:
        """Get all orders for a symbol
        
        Args:
            symbol: Trading pair
            limit: Number of orders to return
            offset: Pagination offset
            
        Returns:
            List of order objects
        """
        params = {
            "symbol": symbol,
            "limit": limit,
            "offset": offset,
        }

        response = await self._request(
            method="GET",
            endpoint="/fapi/v1/allOrders",
            params=params,
            signed=True,
        )

        return [self._parse_order_response(o) for o in response]

    async def get_open_orders(self, symbol: Optional[str] = None) -> list[Order]:
        """Get open orders
        
        Args:
            symbol: Optional trading pair filter
            
        Returns:
            List of open order objects
        """
        params = {}
        if symbol:
            params["symbol"] = symbol

        response = await self._request(
            method="GET",
            endpoint="/fapi/v1/openOrders",
            params=params,
            signed=True,
        )

        return [self._parse_order_response(o) for o in response]

    async def get_account(self) -> Account:
        """Get account information
        
        Returns:
            Account object with positions
        """
        response = await self._request(
            method="GET",
            endpoint="/fapi/v2/account",
            signed=True,
        )

        return self._parse_account_response(response)

    async def get_positions(self, symbol: Optional[str] = None) -> list[Position]:
        """Get current positions
        
        Args:
            symbol: Optional symbol filter
            
        Returns:
            List of position objects
        """
        response = await self._request(
            method="GET",
            endpoint="/fapi/v2/positionRisk",
            signed=True,
        )

        positions = []
        for pos_data in response:
            if symbol and pos_data["symbol"] != symbol:
                continue

            if float(pos_data["positionAmt"]) == 0:
                continue

            position = Position(
                symbol=pos_data["symbol"],
                position_amt=float(pos_data["positionAmt"]),
                entry_price=float(pos_data["entryPrice"]),
                mark_price=float(pos_data["markPrice"]),
                liquidation_price=(
                    float(pos_data["liquidationPrice"])
                    if pos_data["liquidationPrice"] != "0"
                    else None
                ),
                leverage=int(pos_data["leverage"]),
                max_notional=float(pos_data["maxNotional"]),
                unrealized_profit=float(pos_data["unRealizedProfit"]),
                unrealized_profit_pct=float(pos_data["percentage"]),
            )
            positions.append(position)

        return positions

    async def get_balance(self) -> dict:
        """Get account balance
        
        Returns:
            Balance information
        """
        response = await self._request(
            method="GET",
            endpoint="/fapi/v2/balance",
            signed=True,
        )

        return response

    async def health_check(self) -> bool:
        """Check Binance API health
        
        Returns:
            True if API is healthy
        """
        try:
            await self._request(
                method="GET",
                endpoint="/fapi/v1/ping",
                signed=False,
            )
            return True
        except Exception as e:
            logger.error(f"Health check failed: {str(e)}")
            return False

    @staticmethod
    def _parse_order_response(response: dict) -> Order:
        """Parse Binance order response to Order object"""
        return Order(
            symbol=response["symbol"],
            order_id=response["orderId"],
            client_order_id=response["clientOrderId"],
            side=OrderSide(response["side"]),
            order_type=OrderType(response["type"]),
            quantity=float(response["origQty"]),
            price=float(response["price"]) if response["price"] != "0" else None,
            executed_qty=float(response["executedQty"]),
            avg_price=(
                float(response["avgPrice"]) if response["avgPrice"] != "0" else None
            ),
            status=OrderStatus(response["status"]),
            timestamp=response["time"],
        )

    @staticmethod
    def _parse_account_response(response: dict) -> Account:
        """Parse Binance account response to Account object"""
        positions = []
        for pos_data in response.get("positions", []):
            if float(pos_data["positionAmt"]) == 0:
                continue

            position = Position(
                symbol=pos_data["symbol"],
                position_amt=float(pos_data["positionAmt"]),
                entry_price=float(pos_data["entryPrice"]),
                mark_price=float(pos_data["markPrice"]),
                liquidation_price=(
                    float(pos_data["liquidationPrice"])
                    if pos_data["liquidationPrice"] != "0"
                    else None
                ),
                leverage=int(pos_data["leverage"]),
                max_notional=float(pos_data["maxNotional"]),
                unrealized_profit=float(pos_data["unRealizedProfit"]),
                unrealized_profit_pct=float(pos_data["percentage"]),
            )
            positions.append(position)

        return Account(
            total_wallet_balance=float(response["totalWalletBalance"]),
            total_unrealized_profit=float(response["totalUnrealizedProfit"]),
            total_margin_balance=float(response["totalMarginBalance"]),
            available_balance=float(response["availableBalance"]),
            positions=positions,
        )
