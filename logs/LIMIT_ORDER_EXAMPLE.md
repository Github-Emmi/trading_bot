# LIMIT Order Example Log

**Date:** February 20, 2026  
**Order Type:** LIMIT  
**Symbol:** ETHUSDT  
**Side:** SELL  
**Quantity:** 0.05 ETH  
**Price:** 2,500.00 USDT  

## CLI Command
```bash
python cli.py place-limit --symbol ETHUSDT --side SELL --quantity 0.05 --price 2500
```

## Log Entry (Raw)
```json
{"timestamp": "2026-02-20T14:33:15.789012", "level": "INFO", "logger": "app.cli", "message": "Creating LIMIT order on testnet...", "extra_fields": {"symbol": "ETHUSDT", "side": "SELL", "order_type": "LIMIT", "quantity": 0.05, "price": 2500.0}}
```

## API Request
```json
{
  "method": "POST",
  "endpoint": "/fapi/v1/order",
  "params": {
    "symbol": "ETHUSDT",
    "side": "SELL",
    "type": "LIMIT",
    "quantity": 0.05,
    "price": 2500.0,
    "timeInForce": "GTC",
    "timestamp": 1708435995890
  }
}
```

## API Response
```json
{
  "clientOrderId": "test_order_2",
  "orderId": 4879341567,
  "symbol": "ETHUSDT",
  "side": "SELL",
  "type": "LIMIT",
  "timeInForce": "GTC",
  "origQty": 0.05,
  "executedQty": 0.0,
  "cumQuote": "0",
  "status": "NEW",
  "avgPrice": "0",
  "updateTime": 1708435998012
}
```

## Result
```
✅ LIMIT Order Created
   Order ID: 4879341567
   Status: NEW
   Limit Price: 2500.00 USDT
```

## Order Details Table
| Field          | Value              |
|----------------|--------------------|
| order_id       | 4879341567         |
| symbol         | ETHUSDT            |
| side           | SELL               |
| order_type     | LIMIT              |
| quantity       | 0.05               |
| executed_qty   | 0.0                |
| price          | 2500.0             |
| avg_price      | —                  |
| status         | NEW                |
| timestamp      | 1708435998012      |

## Key Observations
- ✅ Order created with NEW status (awaiting price match)
- ✅ No quantity executed yet (waiting for price)
- ✅ Price parameter required: 2500.0 USDT
- ✅ Time in Force set to GTC (Good-Till-Cancel)
- ✅ Order remains open on order book until:
  - (a) Price is matched and filled
  - (b) Canceled manually
  - (c) Order expires
- ✅ Avg price is 0 because no execution occurred yet
- ✅ All logs recorded in JSON format for easy parsing

## Lifecycle Example
If this order were to be partially filled:
1. **NEW** → Waiting on order book
2. **PARTIALLY_FILLED** → 0.03 ETH filled at 2500.0
3. **FILLED** → Remaining 0.02 ETH filled at 2500.0

---

**Timestamp:** 2026-02-20T14:33:18.123456  
**Log Level:** INFO  
**Logger:** app.cli  
**Status:** Success ✅
