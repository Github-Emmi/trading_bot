"""Account management service"""

from typing import Optional

from app.infrastructure.binance_client import BinanceClient
from app.logger import get_logger
from app.models.domain import Account, Position

logger = get_logger(__name__)


class AccountService:
    """Service for managing account information"""

    def __init__(self, binance_client: BinanceClient):
        """Initialize account service
        
        Args:
            binance_client: Binance API client
        """
        self.binance_client = binance_client

    async def get_account(self) -> Account:
        """Get account information with positions
        
        Returns:
            Account object with all positions
        """
        logger.info("Fetching account information")

        account = await self.binance_client.get_account()

        logger.info(
            "Account information retrieved",
            extra={
                "extra_fields": {
                    "total_wallet_balance": account.total_wallet_balance,
                    "positions_count": len(account.positions),
                }
            },
        )

        return account

    async def get_positions(self, symbol: Optional[str] = None) -> list[Position]:
        """Get current positions
        
        Args:
            symbol: Optional symbol filter
            
        Returns:
            List of positions
        """
        logger.info(f"Fetching positions", extra={"extra_fields": {"symbol": symbol}})

        positions = await self.binance_client.get_positions(symbol)

        logger.info(
            "Positions retrieved",
            extra={"extra_fields": {"count": len(positions)}},
        )

        return positions

    async def get_balance(self) -> dict:
        """Get account balance
        
        Returns:
            Balance information
        """
        logger.info("Fetching balance")

        balance = await self.binance_client.get_balance()

        return balance
