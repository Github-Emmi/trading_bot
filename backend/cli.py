#!/usr/bin/env python3
"""
Trading Bot CLI - Command-line interface for placing orders on Binance Futures Testnet

Usage:
    python cli.py --help                                                # Show help
    python cli.py place-market --symbol BTCUSDT --side BUY --quantity 0.001      # Market order
    python cli.py place-limit --symbol BTCUSDT --side SELL --quantity 0.001 --price 50000  # Limit order
    python cli.py get-order --symbol BTCUSDT --order-id 123456          # Get order details
    python cli.py get-open --symbol BTCUSDT                              # List open orders
"""

import asyncio
from typing import Optional
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from app.config import get_settings
from app.exceptions import (
    BinanceAPIException,
    ValidationException,
    ConnectionException,
    TimeoutException,
    RateLimitException,
)
from app.infrastructure.binance_client import BinanceClient
from app.logger import setup_logging, get_logger
from app.services.order_service import OrderService

# Initialize CLI app and console
app = typer.Typer(
    name="Trading Bot CLI",
    help="Place and manage orders on Binance Futures Testnet",
    no_args_is_help=True,
)
console = Console()
logger = get_logger(__name__)

# Configure logging
setup_logging()


def display_success(title: str, message: str) -> None:
    """Display success message with rich formatting"""
    console.print(
        Panel(message, title=f"✅ {title}", style="bold green", border_style="green", box=box.ROUNDED)
    )


def display_error(title: str, message: str) -> None:
    """Display error message with rich formatting"""
    console.print(
        Panel(message, title=f"❌ {title}", style="bold red", border_style="red", box=box.ROUNDED)
    )


def display_info(title: str, message: str) -> None:
    """Display info message with rich formatting"""
    console.print(
        Panel(message, title=f"ℹ️  {title}", style="bold blue", border_style="blue", box=box.ROUNDED)
    )


def display_order_summary(order_dict: dict) -> None:
    """Display order details in a formatted table"""
    table = Table(title="Order Details", box=box.ROUNDED, show_header=True)
    table.add_column("Field", style="cyan", no_wrap=True)
    table.add_column("Value", style="magenta")

    field_order = [
        "order_id",
        "symbol",
        "side",
        "order_type",
        "quantity",
        "executed_qty",
        "price",
        "avg_price",
        "status",
        "timestamp",
    ]

    for field in field_order:
        if field in order_dict:
            value = order_dict[field]
            if value is None:
                value = "—"
            table.add_row(field, str(value))

    console.print(table)


@app.command()
def place_market(
    symbol: str = typer.Option(..., help="Trading pair (e.g., BTCUSDT)"),
    side: str = typer.Option(..., help="BUY or SELL"),
    quantity: float = typer.Option(..., gt=0, help="Order quantity"),
) -> None:
    """Place a MARKET order on Binance Futures Testnet

    Example:
        python cli.py place-market --symbol BTCUSDT --side BUY --quantity 0.001
    """
    asyncio.run(_place_market_async(symbol=symbol.upper(), side=side.upper(), quantity=quantity))


async def _place_market_async(symbol: str, side: str, quantity: float) -> None:
    """Async implementation of place-market command"""
    settings = get_settings()

    console.print(f"\n📊 Creating MARKET order on {settings.environment.upper()}...")
    console.print(f"   Symbol: {symbol} | Side: {side} | Quantity: {quantity}\n")

    try:
        # Validate inputs
        valid_sides = ["BUY", "SELL"]
        if side not in valid_sides:
            raise ValidationException(f"Side must be one of {valid_sides}")

        if quantity <= 0:
            raise ValidationException("Quantity must be greater than 0")

        async with BinanceClient(settings) as client:
            service = OrderService(client)
            order = await service.create_order(
                symbol=symbol,
                side=side,
                order_type="MARKET",
                quantity=quantity,
                price=None,
            )

        # Display success
        display_success(
            "MARKET Order Created",
            f"Order ID: {order.order_id}\nStatus: {order.status.value}\nExecuted: {order.executed_qty} {symbol.replace('USDT', '')}",
        )

        # Display full order details
        display_order_summary(order.to_dict())

        console.print("\n✅ Order placed successfully!")
        console.print(f"📝 Check logs at: logs/trading_bot.log\n")

    except ValidationException as e:
        display_error("Validation Error", str(e))
        logger.error(f"Validation error: {str(e)}")
        raise typer.Exit(code=1)

    except BinanceAPIException as e:
        display_error("Binance API Error", f"{e.message}\nCode: {e.code}")
        logger.error(f"Binance API error: {e.message}")
        raise typer.Exit(code=1)

    except (ConnectionException, TimeoutException) as e:
        display_error("Connection Error", str(e))
        logger.error(f"Connection error: {str(e)}")
        raise typer.Exit(code=1)

    except RateLimitException:
        display_error("Rate Limit", "Too many requests. Please wait and try again.")
        raise typer.Exit(code=1)

    except Exception as e:
        display_error("Unexpected Error", str(e))
        logger.error(f"Unexpected error: {str(e)}")
        raise typer.Exit(code=1)


@app.command()
def place_limit(
    symbol: str = typer.Option(..., help="Trading pair (e.g., BTCUSDT)"),
    side: str = typer.Option(..., help="BUY or SELL"),
    quantity: float = typer.Option(..., gt=0, help="Order quantity"),
    price: float = typer.Option(..., gt=0, help="Limit price"),
) -> None:
    """Place a LIMIT order on Binance Futures Testnet

    Example:
        python cli.py place-limit --symbol BTCUSDT --side SELL --quantity 0.001 --price 50000
    """
    asyncio.run(
        _place_limit_async(symbol=symbol.upper(), side=side.upper(), quantity=quantity, price=price)
    )


async def _place_limit_async(symbol: str, side: str, quantity: float, price: float) -> None:
    """Async implementation of place-limit command"""
    settings = get_settings()

    console.print(f"\n📊 Creating LIMIT order on {settings.environment.upper()}...")
    console.print(f"   Symbol: {symbol} | Side: {side} | Quantity: {quantity} | Price: {price}\n")

    try:
        # Validate inputs
        valid_sides = ["BUY", "SELL"]
        if side not in valid_sides:
            raise ValidationException(f"Side must be one of {valid_sides}")

        if quantity <= 0:
            raise ValidationException("Quantity must be greater than 0")

        if price <= 0:
            raise ValidationException("Price must be greater than 0")

        async with BinanceClient(settings) as client:
            service = OrderService(client)
            order = await service.create_order(
                symbol=symbol,
                side=side,
                order_type="LIMIT",
                quantity=quantity,
                price=price,
            )

        # Display success
        display_success(
            "LIMIT Order Created",
            f"Order ID: {order.order_id}\nStatus: {order.status.value}\nLimit Price: {price} USDT",
        )

        # Display full order details
        display_order_summary(order.to_dict())

        console.print("\n✅ Limit order placed successfully!")
        console.print(f"📝 Check logs at: logs/trading_bot.log\n")

    except ValidationException as e:
        display_error("Validation Error", str(e))
        logger.error(f"Validation error: {str(e)}")
        raise typer.Exit(code=1)

    except BinanceAPIException as e:
        display_error("Binance API Error", f"{e.message}\nCode: {e.code}")
        logger.error(f"Binance API error: {e.message}")
        raise typer.Exit(code=1)

    except (ConnectionException, TimeoutException) as e:
        display_error("Connection Error", str(e))
        logger.error(f"Connection error: {str(e)}")
        raise typer.Exit(code=1)

    except RateLimitException:
        display_error("Rate Limit", "Too many requests. Please wait and try again.")
        raise typer.Exit(code=1)

    except Exception as e:
        display_error("Unexpected Error", str(e))
        logger.error(f"Unexpected error: {str(e)}")
        raise typer.Exit(code=1)


@app.command()
def get_order(
    symbol: str = typer.Option(..., help="Trading pair (e.g., BTCUSDT)"),
    order_id: int = typer.Option(..., help="Order ID"),
) -> None:
    """Get order details by order ID

    Example:
        python cli.py get-order --symbol BTCUSDT --order-id 12345
    """
    asyncio.run(_get_order_async(symbol=symbol.upper(), order_id=order_id))


async def _get_order_async(symbol: str, order_id: int) -> None:
    """Async implementation of get-order command"""
    settings = get_settings()

    console.print(f"\n📋 Fetching order details...\n")

    try:
        async with BinanceClient(settings) as client:
            service = OrderService(client)
            order = await service.get_order(symbol=symbol, order_id=order_id)

        display_success("Order Found", f"Symbol: {symbol} | Order ID: {order_id}")
        display_order_summary(order.to_dict())
        console.print()

    except BinanceAPIException as e:
        display_error("Binance API Error", f"{e.message}\nCode: {e.code}")
        raise typer.Exit(code=1)

    except Exception as e:
        display_error("Error", str(e))
        raise typer.Exit(code=1)


@app.command()
def get_open(
    symbol: Optional[str] = typer.Option(None, help="Optional: filter by symbol (e.g., BTCUSDT)"),
) -> None:
    """List all open orders (optionally filtered by symbol)

    Example:
        python cli.py get-open
        python cli.py get-open --symbol BTCUSDT
    """
    asyncio.run(_get_open_async(symbol=symbol.upper() if symbol else None))


async def _get_open_async(symbol: Optional[str]) -> None:
    """Async implementation of get-open command"""
    settings = get_settings()

    console.print(f"\n📋 Fetching open orders...\n")

    try:
        async with BinanceClient(settings) as client:
            service = OrderService(client)
            orders = await service.get_open_orders(symbol=symbol)

        if not orders:
            display_info("No Open Orders", "You have no open orders at this time.")
            console.print()
            return

        # Create table
        table = Table(title=f"Open Orders ({len(orders)})", box=box.ROUNDED, show_header=True)
        table.add_column("Order ID", style="cyan", no_wrap=True)
        table.add_column("Symbol", style="magenta")
        table.add_column("Side", style="yellow")
        table.add_column("Type", style="green")
        table.add_column("Qty", style="blue")
        table.add_column("Price", style="red")
        table.add_column("Status", style="white")

        for order in orders:
            table.add_row(
                str(order.order_id),
                order.symbol,
                order.side.value,
                order.order_type.value,
                str(order.quantity),
                str(order.price) if order.price else "—",
                order.status.value,
            )

        console.print(table)
        console.print()

    except BinanceAPIException as e:
        display_error("Binance API Error", f"{e.message}\nCode: {e.code}")
        raise typer.Exit(code=1)

    except Exception as e:
        display_error("Error", str(e))
        raise typer.Exit(code=1)


@app.command()
def show_config() -> None:
    """Display current configuration settings"""
    settings = get_settings()

    table = Table(title="Configuration", box=box.ROUNDED, show_header=True)
    table.add_column("Setting", style="cyan", no_wrap=True)
    table.add_column("Value", style="magenta")

    table.add_row("Environment", settings.environment.upper())
    table.add_row("Base URL", settings.binance_base_url)
    table.add_row("API Host", settings.api_host)
    table.add_row("API Port", str(settings.api_port))
    table.add_row("Log Level", settings.log_level)
    table.add_row("Rate Limit", f"{settings.rate_limit_orders_per_minute} orders/min")

    console.print(table)
    console.print()


@app.callback()
def setup() -> None:
    """Setup CLI callbacks"""
    pass


if __name__ == "__main__":
    app()
