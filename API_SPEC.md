# API Specification

## Overview
This document describes the complete REST API for the Trading Bot platform.

## Base URL
```
https://api.trading-bot.com  (Production)
http://localhost:8000        (Development)
```

## Authentication
Currently, no authentication is required. In production, implement JWT-based authentication.

## Response Format

### Success Response
```json
{
  "data": { /* response data */ },
  "status": "success"
}
```

### Error Response
```json
{
  "error": "Error Type",
  "message": "Detailed error message",
  "status": "failed"
}
```

## Endpoints

### Health & Status

#### GET /health
API health check.

**Response:**
```json
{
  "status": "healthy",
  "message": "Trading Bot API is running"
}
```

#### GET /health/binance
Check Binance API connectivity.

**Response:**
```json
{
  "status": "healthy",
  "binance": "connected",
  "environment": "testnet"
}
```

#### GET /readiness
Kubernetes readiness probe.

**Response:**
```json
{
  "ready": true,
  "environment": "testnet"
}
```

### Order Management

#### POST /api/orders/create
Create a new order.

**Request Body:**
```json
{
  "symbol": "BTCUSDT",
  "side": "BUY",
  "order_type": "LIMIT",
  "quantity": 0.001,
  "price": 45000.0
}
```

**Response:**
```json
{
  "symbol": "BTCUSDT",
  "order_id": 123456,
  "client_order_id": "abc123",
  "side": "BUY",
  "order_type": "LIMIT",
  "quantity": 0.001,
  "price": 45000.0,
  "executed_qty": 0.001,
  "avg_price": 45000.0,
  "status": "FILLED",
  "timestamp": 1645123456789
}
```

**Errors:**
- 400: Validation error
- 500: Binance API error

#### DELETE /api/orders/cancel
Cancel an open order.

**Request Body:**
```json
{
  "symbol": "BTCUSDT",
  "order_id": 123456
}
```

**Response:** Same as create order response.

#### GET /api/orders/open
Get open orders.

**Query Parameters:**
- `symbol` (optional): Filter by symbol

**Response:**
```json
[
  {
    "symbol": "BTCUSDT",
    "order_id": 123456,
    "client_order_id": "abc123",
    ...
  }
]
```

#### GET /api/orders/history/{symbol}
Get order history for a symbol.

**Query Parameters:**
- `limit` (default: 100)
- `offset` (default: 0)

**Response:**
```json
{
  "symbol": "BTCUSDT",
  "orders": [
    { /* order objects */ }
  ],
  "total_count": 10
}
```

#### GET /api/orders/{symbol}/{order_id}
Get specific order details.

**Response:** Order object.

### Account Management

#### GET /api/account
Get account information with positions.

**Response:**
```json
{
  "total_wallet_balance": 10000.0,
  "total_unrealized_profit": 500.0,
  "total_margin_balance": 10500.0,
  "available_balance": 9000.0,
  "positions": [
    {
      "symbol": "BTCUSDT",
      "position_amt": 0.001,
      "entry_price": 45000.0,
      "mark_price": 46000.0,
      "liquidation_price": 10000.0,
      "leverage": 10,
      "max_notional": 1000000.0,
      "unrealized_profit": 100.0,
      "unrealized_profit_pct": 0.22
    }
  ]
}
```

#### GET /api/account/positions
Get current positions.

**Query Parameters:**
- `symbol` (optional): Filter by symbol

**Response:**
```json
[
  {
    "symbol": "BTCUSDT",
    "position_amt": 0.001,
    ...
  }
]
```

## Error Codes

| Code | Message | Description |
|------|---------|-------------|
| 400 | Validation Error | Invalid request parameters |
| 401 | Unauthorized | Missing or invalid authentication |
| 429 | Rate Limit | Too many requests |
| 500 | Binance API Error | External API error |
| 500 | Internal Server Error | Unexpected server error |

## Rate Limiting

All endpoints are subject to rate limiting:
- **Default**: 100 requests per minute
- **Header**: `X-RateLimit-Remaining`

When rate limit is exceeded:
```json
{
  "error": "Rate Limit Error",
  "message": "Rate limit exceeded",
  "status": "failed"
}
```

## Examples

### Complete Order Lifecycle

1. **Create Limit Order**
```bash
curl -X POST http://localhost:8000/api/orders/create \
  -H "Content-Type: application/json" \
  -d '{
    "symbol": "BTCUSDT",
    "side": "BUY",
    "order_type": "LIMIT",
    "quantity": 0.001,
    "price": 45000
  }'
```

2. **Check Open Orders**
```bash
curl http://localhost:8000/api/orders/open
```

3. **Cancel Order**
```bash
curl -X DELETE http://localhost:8000/api/orders/cancel \
  -H "Content-Type: application/json" \
  -d '{
    "symbol": "BTCUSDT",
    "order_id": 123456
  }'
```

4. **Get Account Status**
```bash
curl http://localhost:8000/api/account
```

## WebSocket (Future)

WebSocket support for real-time updates is planned:
```
ws://localhost:8000/ws/trading
```

### Messages
```json
{
  "type": "order_update",
  "data": { /* order data */ }
}
```

---

**API Version**: 1.0.0  
**Last Updated**: February 2024
