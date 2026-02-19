"""Custom exceptions for the trading bot application"""


class TradingBotException(Exception):
    """Base exception for trading bot"""

    pass


class BinanceAPIException(TradingBotException):
    """Exception raised for Binance API errors"""

    def __init__(self, message: str, code: int | None = None, response: dict | None = None):
        self.message = message
        self.code = code
        self.response = response
        super().__init__(self.message)


class ValidationException(TradingBotException):
    """Exception raised for validation errors"""

    pass


class OrderException(TradingBotException):
    """Exception raised for order-related errors"""

    pass


class InsufficientBalanceException(OrderException):
    """Exception raised when account balance is insufficient"""

    pass


class InvalidOrderException(OrderException):
    """Exception raised for invalid order parameters"""

    pass


class ConnectionException(TradingBotException):
    """Exception raised for connection errors"""

    pass


class TimeoutException(TradingBotException):
    """Exception raised for timeout errors"""

    pass


class RateLimitException(TradingBotException):
    """Exception raised when rate limit is exceeded"""

    pass
