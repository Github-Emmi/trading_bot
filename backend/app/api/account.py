"""Account management routes"""

from typing import Optional

from fastapi import APIRouter, Depends

from app.config import Settings, get_settings
from app.infrastructure.binance_client import BinanceClient
from app.logger import get_logger
from app.models.responses import AccountResponse, PositionResponse
from app.services.account_service import AccountService

logger = get_logger(__name__)

router = APIRouter(prefix="/api/account", tags=["account"])


@router.get("", response_model=AccountResponse)
async def get_account(
    settings: Settings = Depends(get_settings),
) -> AccountResponse:
    """Get account information with positions
    
    Args:
        settings: Application settings
        
    Returns:
        Account information
    """
    async with BinanceClient(settings) as client:
        service = AccountService(client)
        account = await service.get_account()

    return AccountResponse(
        total_wallet_balance=account.total_wallet_balance,
        total_unrealized_profit=account.total_unrealized_profit,
        total_margin_balance=account.total_margin_balance,
        available_balance=account.available_balance,
        positions=[
            PositionResponse(
                symbol=pos.symbol,
                position_amt=pos.position_amt,
                entry_price=pos.entry_price,
                mark_price=pos.mark_price,
                liquidation_price=pos.liquidation_price,
                leverage=pos.leverage,
                max_notional=pos.max_notional,
                unrealized_profit=pos.unrealized_profit,
                unrealized_profit_pct=pos.unrealized_profit_pct,
            )
            for pos in account.positions
        ],
    )


@router.get("/positions", response_model=list[PositionResponse])
async def get_positions(
    symbol: Optional[str] = None,
    settings: Settings = Depends(get_settings),
) -> list[PositionResponse]:
    """Get current positions
    
    Args:
        symbol: Optional symbol filter
        settings: Application settings
        
    Returns:
        List of positions
    """
    async with BinanceClient(settings) as client:
        service = AccountService(client)
        positions = await service.get_positions(symbol=symbol)

    return [
        PositionResponse(
            symbol=pos.symbol,
            position_amt=pos.position_amt,
            entry_price=pos.entry_price,
            mark_price=pos.mark_price,
            liquidation_price=pos.liquidation_price,
            leverage=pos.leverage,
            max_notional=pos.max_notional,
            unrealized_profit=pos.unrealized_profit,
            unrealized_profit_pct=pos.unrealized_profit_pct,
        )
        for pos in positions
    ]
