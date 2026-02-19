"""Structured logging configuration"""

import json
import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict

from app.config import get_settings


class JSONFormatter(logging.Formatter):
    """Custom JSON formatter for structured logging"""

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as JSON"""
        log_data: Dict[str, Any] = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }

        # Add extra fields if present
        if hasattr(record, "extra_fields"):
            log_data.update(record.extra_fields)

        # Add exception info if present
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_data)


class TextFormatter(logging.Formatter):
    """Simple text formatter"""

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as text"""
        return (
            f"[{self.formatTime(record)}] {record.levelname} - {record.name} - {record.getMessage()}"
        )


def setup_logging() -> None:
    """Configure structured logging for the application"""
    settings = get_settings()

    # Create logs directory
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)

    # Root logger configuration
    root_logger = logging.getLogger()
    root_logger.setLevel(settings.log_level)

    # Remove existing handlers
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(settings.log_level)

    # File handler
    file_handler = logging.FileHandler(logs_dir / "trading_bot.log")
    file_handler.setLevel(settings.log_level)

    # Set formatters
    if settings.log_format == "json":
        formatter = JSONFormatter()
    else:
        formatter = TextFormatter()

    console_handler.setFormatter(formatter)
    file_handler.setFormatter(formatter)

    # Add handlers
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)

    # Configure specific loggers
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("asyncio").setLevel(logging.WARNING)


def get_logger(name: str) -> logging.LoggerAdapter:
    """Get logger instance with extra context support"""
    logger = logging.getLogger(name)
    return logging.LoggerAdapter(logger, extra={})
