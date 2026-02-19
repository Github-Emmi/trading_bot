"""Order management routes"""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status

from app.config import Settings, get_settings
from app.infrastructure.binance_client import BinanceClient
from app.logger import get_logger
from app.models.requests import CreateOrderRequest, CancelOrderRequest
from app.models.responses import OrderResponse, OrderHistoryResponse
from app.services.order_service import OrderService

logger = get_logger(__name__)

router = APIRouter(prefix="/api/orders", tags=["orders"])


async def get_order_service(
    settings: Settings = Depends(get_settings),
) -> OrderService:
    """Dependency injection for order service"""
    async with BinanceClient(settings) as client:
        return OrderService(client)


@router.post("/create", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
async def create_order(
    request: CreateOrderRequest,
    settings: Settings = Depends(get_settings),
) -> OrderResponse:
    """Create a new order
    
    Args:
        request: Order creation request
        settings: Application settings
        
    Returns:
        Created order details
    """
    async with BinanceClient(settings) as client:
        service = OrderService(client)
        order = await service.create_order(
            symbol=request.symbol,
            side=request.side,
            order_type=request.order_type,
            quantity=request.quantity,
            price=request.price,
        )

    return OrderResponse(
        symbol=order.symbol,
        order_id=order.order_id,
        client_order_id=order.client_order_id,
        side=order.side.value,
        order_type=order.order_type.value,
        quantity=order.quantity,
        price=order.price,
        executed_qty=order.executed_qty,
        avg_price=order.avg_price,
        status=order.status.value,
        timestamp=order.timestamp,
    )


@router.delete("/cancel", response_model=OrderResponse)
async def cancel_order(
    request: CancelOrderRequest,
    settings: Settings = Depends(get_settings),
) -> OrderResponse:
    """Cancel an open order
    
    Args:
        request: Order cancellation request
        settings: Application settings
        
    Returns:
        Canceled order details
    """
    async with BinanceClient(settings) as client:
        service = OrderService(client)
        order = await service.cancel_order(
            symbol=request.symbol,
            order_id=request.order_id,
        )

    return OrderResponse(
        symbol=order.symbol,
        order_id=order.order_id,
        client_order_id=order.client_order_id,
        side=order.side.value,
        order_type=order.order_type.value,
        quantity=order.quantity,
        price=order.price,
        executed_qty=order.executed_qty,
        avg_price=order.avg_price,
        status=order.status.value,
        timestamp=order.timestamp,
    )


@router.get("/{symbol}/{order_id}", response_model=OrderResponse)
async def get_order(
    symbol: str,
    order_id: int,
    settings: Settings = Depends(get_settings),
) -> OrderResponse:
    """Get order details
    
    Args:
        symbol: Trading pair
        order_id: Order ID
        settings: Application settings
        
    Returns:
        Order details
    """
    async with BinanceClient(settings) as client:
        service = OrderService(client)
        order = await service.get_order(symbol=symbol, order_id=order_id)

    return OrderResponse(
        symbol=order.symbol,
        order_id=order.order_id,
        client_order_id=order.client_order_id,
        side=order.side.value,
        order_type=order.order_type.value,
        quantity=order.quantity,
        price=order.price,
        executed_qty=order.executed_qty,
        avg_price=order.avg_price,
        status=order.status.value,
        timestamp=order.timestamp,
    )


@router.get("/open", response_model=list[OrderResponse])
async def get_open_orders(
    symbol: Optional[str] = None,
    settings: Settings = Depends(get_settings),
) -> list[OrderResponse]:
    """Get all open orders
    
    Args:
        symbol: Optional symbol filter
        settings: Application settings
        
    Returns:
        List of open orders
    """
    async with BinanceClient(settings) as client:
        service = OrderService(client)
        orders = await service.get_open_orders(symbol=symbol)

    return [
        OrderResponse(
            symbol=order.symbol,
            order_id=order.order_id,
            client_order_id=order.client_order_id,
            side=order.side.value,
            order_type=order.order_type.value,
            quantity=order.quantity,
            price=order.price,
            executed_qty=order.executed_qty,
            avg_price=order.avg_price,
            status=order.status.value,
            timestamp=order.timestamp,
        )
        for order in orders
    ]


@router.get("/history/{symbol}", response_model=OrderHistoryResponse)
async def get_order_history(
    symbol: str,
    limit: int = 100,
    offset: int = 0,
    settings: Settings = Depends(get_settings),
) -> OrderHistoryResponse:
    """Get order history for a symbol
    
    Args:
        symbol: Trading pair
        limit: Number of orders to return
        offset: Pagination offset
        settings: Application settings
        
    Returns:
        Order history
    """
    async with BinanceClient(settings) as client:
        service = OrderService(client)
        orders = await service.get_order_history(
            symbol=symbol,
            limit=limit,
            offset=offset,
        )

    return OrderHistoryResponse(
        symbol=symbol,
        orders=[
            OrderResponse(
                symbol=order.symbol,
                order_id=order.order_id,
                client_order_id=order.client_order_id,
                side=order.side.value,
                order_type=order.order_type.value,
                quantity=order.quantity,
                price=order.price,
                executed_qty=order.executed_qty,
                avg_price=order.avg_price,
                status=order.status.value,
                timestamp=order.timestamp,
            )
            for order in orders
        ],
        total_count=len(orders),
    )
