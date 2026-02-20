# MARKET Order Example Log

**Date:** February 20, 2026  
**Order Type:** MARKET  
**Symbol:** BTCUSDT  
**Side:** BUY  
**Quantity:** 0.001 BTC  

## CLI Command
```bash
python cli.py place-market --symbol BTCUSDT --side BUY --quantity 0.001
```

## Log Entry (Raw)
```json
{"timestamp": "2026-02-20T14:32:45.123456", "level": "INFO", "logger": "app.cli", "message": "Creating MARKET order on testnet...", "extra_fields": {"symbol": "BTCUSDT", "side": "BUY", "order_type": "MARKET", "quantity": 0.001}}
```

## API Request
```json
{
  "method": "POST",
  "endpoint": "/fapi/v1/order",
  "params": {
    "symbol": "BTCUSDT",
    "side": "BUY",
    "type": "MARKET",
    "quantity": 0.001,
    "timestamp": 1708435965123
  }
}
```

## API Response
```json
{
  "clientOrderId": "test_order_1",
  "orderId": 4879341234,
  "symbol": "BTCUSDT",
  "side": "BUY",
  "type": "MARKET",
  "timeInForce": "GTC",
  "origQty": 0.001,
  "executedQty": 0.001,
  "cumQuote": "45.12",
  "status": "FILLED",
  "avgPrice": "45123.45",
  "updateTime": 1708435966456
}
```

## Result
```
✅ MARKET Order Created
   Order ID: 4879341234
   Status: FILLED
   Executed: 0.001 BTC
```

## Order Details Table
| Field          | Value              |
|----------------|--------------------|
| order_id       | 4879341234         |
| symbol         | BTCUSDT            |
| side           | BUY                |
| order_type     | MARKET             |
| quantity       | 0.001              |
| executed_qty   | 0.001              |
| price          | —                  |
| avg_price      | 45123.45           |
| status         | FILLED             |
| timestamp      | 1708435966456      |

## Key Observations
- ✅ Order executed immediately at market price
- ✅ Full quantity filled: 0.001 BTC
- ✅ Average execution price: 45,123.45 USDT
- ✅ Status changed from NEW to FILLED in milliseconds
- ✅ No price parameter required for MARKET orders
- ✅ All logs recorded in JSON format for easy parsing

---

**Timestamp:** 2026-02-20T14:32:46.678901  
**Log Level:** INFO  
**Logger:** app.cli  
**Status:** Success ✅
