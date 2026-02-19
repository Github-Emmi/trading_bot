"""Application settings and configuration"""

import os
from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application configuration settings"""

    # App
    app_name: str = "Trading Bot API"
    app_version: str = "1.0.0"
    debug: bool = Field(default=False, env="DEBUG")

    # API
    api_host: str = Field(default="0.0.0.0", env="API_HOST")
    api_port: int = Field(default=8000, env="API_PORT")

    # Environment
    environment: Literal["testnet", "mainnet"] = Field(default="testnet", env="ENVIRONMENT")

    # Binance Configuration
    binance_api_key: str = Field(..., env="BINANCE_API_KEY")
    binance_secret_key: str = Field(..., env="BINANCE_SECRET_KEY")
    binance_testnet_url: str = "https://testnet.binancefuture.com"
    binance_mainnet_url: str = "https://fapi.binance.com"

    # Logging
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    log_format: str = "json"  # json or text

    # Database (MongoDB)
    mongodb_url: str = Field(
        default="mongodb://localhost:27017", env="MONGODB_URL"
    )
    mongodb_db_name: str = Field(default="trading_bot", env="MONGODB_DB_NAME")

    # Rate Limiting
    rate_limit_orders_per_minute: int = Field(default=100, env="RATE_LIMIT_ORDERS_PER_MINUTE")

    # Timeouts
    binance_request_timeout: int = Field(default=30, env="BINANCE_REQUEST_TIMEOUT")
    binance_connection_timeout: int = Field(default=10, env="BINANCE_CONNECTION_TIMEOUT")

    # Retry Configuration
    max_retries: int = Field(default=3, env="MAX_RETRIES")
    retry_backoff_factor: float = Field(default=1.1, env="RETRY_BACKOFF_FACTOR")

    @property
    def binance_base_url(self) -> str:
        """Get Binance API URL based on environment"""
        if self.environment == "mainnet":
            return self.binance_mainnet_url
        return self.binance_testnet_url

    @property
    def is_mainnet(self) -> bool:
        """Check if running on mainnet"""
        return self.environment == "mainnet"

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()
