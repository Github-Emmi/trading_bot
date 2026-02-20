# Trading Bot - Quick Reference Guide

## 🚀 Quick Start (5 minutes)

### 1. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
cp .env.example .env
# Edit .env with your Binance API keys:
# BINANCE_API_KEY=your_key
# BINANCE_SECRET_KEY=your_secret
# ENVIRONMENT=testnet
```

### 3. Run the Trading Bot

**Option A: CLI (Command-line interface)**
```bash
python cli.py --help    # Show all commands
```

**Option B: REST API Server**
```bash
python main.py          # Starts at http://localhost:8000
```

---

## 📌 CLI Command Summary

### Place Orders
```bash
# Market order
python cli.py place-market --symbol BTCUSDT --side BUY --quantity 0.001

# Limit order
python cli.py place-limit --symbol BTC USDT --side SELL --quantity 0.001 --price 50000
```

### View Orders
```bash
# Get specific order
python cli.py get-order --symbol BTCUSDT --order-id 123456

# List all open orders
python cli.py get-open

# Filter by symbol
python cli.py get-open --symbol BTCUSDT
```

### Configuration
```bash
# Show current settings
python cli.py show-config

# Get help
python cli.py --help
```

---

## 📋 API Endpoints (REST)

### Create Order
```bash
curl -X POST http://localhost:8000/api/orders/create \
  -H "Content-Type: application/json" \
  -d '{
    "symbol": "BTCUSDT",
    "side": "BUY",
    "order_type": "MARKET",
    "quantity": 0.001
  }'
```

### Get Order
```bash
curl http://localhost:8000/api/orders/BTCUSDT/123456
```

### Cancel Order
```bash
curl -X DELETE http://localhost:8000/api/orders/cancel \
  -H "Content-Type: application/json" \
  -d '{
    "symbol": "BTCUSDT",
    "order_id": 123456
  }'
```

### List Open Orders
```bash
curl http://localhost:8000/api/orders/open?symbol=BTCUSDT
```

---

## 📁 File Structure

```
backend/
├── cli.py                    # ← CLI entry point (new!)
├── main.py                   # REST API entry point
├── requirements.txt          # Python dependencies
├── app/
│   ├── main.py              # FastAPI app factory
│   ├── config/
│   │   └── settings.py      # Configuration
│   ├── infrastructure/
│   │   └── binance_client.py # Binance wrapper
│   ├── services/
│   │   └── order_service.py # Business logic
│   ├── models/
│   │   ├── domain.py        # Data models
│   │   ├── requests.py      # Input schemas
│   │   └── responses.py     # Output schemas
│   └── api/
│       ├── orders.py        # Order endpoints
│       └── account.py       # Account endpoints
└── logs/
    ├── trading_bot.log              # All logs
    ├── trading_bot_examples.log     # Example logs (new!)
    ├── MARKET_ORDER_EXAMPLE.md      # Market example (new!)
    └── LIMIT_ORDER_EXAMPLE.md       # Limit example (new!)
```

---

## 🔍 Example Outputs

### CLI: Place Market Order
```
📊 Creating MARKET order on TESTNET...
   Symbol: BTCUSDT | Side: BUY | Quantity: 0.001

┌─────────────────────────────────────────┐
│ ✅ MARKET Order Created                 │
│ Order ID: 4879341234                   │
│ Status: FILLED                         │
│ Executed: 0.001 BTC                    │
└─────────────────────────────────────────┘

Field          Value
order_id       4879341234
symbol         BTCUSDT
side           BUY
order_type     MARKET
quantity       0.001
executed_qty   0.001
avg_price      45123.45
status         FILLED

✅ Order placed successfully!
📝 Check logs at: logs/trading_bot.log
```

### CLI: List Open Orders
```
┌─────────────────────────────────────────────────────────────┐
│ Open Orders (2)                                             │
├──────────┬─────────┬──────┬─────────┬─────┬─────────┬──────┐
│ Order ID │ Symbol  │ Side │ Type    │ Qty │ Price   │Status│
├──────────┼─────────┼──────┼─────────┼─────┼─────────┼──────┤
│ 123456   │BTCUSDT  │ BUY  │ LIMIT   │0.01 │ 45000   │ NEW  │
│ 789012   │ETHUSDT  │ SELL │ MARKET  │0.5  │ —       │FILLED│
└──────────┴─────────┴──────┴─────────┴─────┴─────────┴──────┘
```

---

## ⚙️ Environment Settings

### .env Configuration
```bash
# Required
BINANCE_API_KEY=your_api_key_here
BINANCE_SECRET_KEY=your_secret_key_here

# Optional (defaults shown)
ENVIRONMENT=testnet              # or mainnet
API_HOST=0.0.0.0
API_PORT=8000
LOG_LEVEL=INFO                   # DEBUG, INFO, WARNING, ERROR
RATE_LIMIT_ORDERS_PER_MINUTE=100
```

---

## 🔒 Security Notes

✅ **DO:**
- Keep `.env` secret (never commit to git)
- Use testnet for testing
- Rotate API keys regularly

❌ **DON'T:**
- Commit `.env` to git
- Share API keys
- Paste keys in logs

---

## 📊 Status Check

### Check API Health
```bash
curl http://localhost:8000/health
```

### Check Binance Connection
```bash
curl http://localhost:8000/health/binance
```

### View Logs
```bash
# Follow logs in real-time
tail -f logs/trading_bot.log

# View JSON formatted logs
cat logs/trading_bot.log | jq .

# Show last 20 lines
tail -20 logs/trading_bot.log
```

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| ModuleNotFoundError: typer | `pip install -r requirements.txt` |
| Invalid API key | Check `.env` and regenerate keys |
| Connection refused | Start API with `python main.py` |
| Order rejected | Check balance, symbol, quantity on testnet |
| Timeout error | Check internet connection |

---

## 📚 Learn More

- [Full README](README.md)
- [API Spec](API_SPEC.md)
- [Architecture](ARCHITECTURE.md)
- [Market Order Example](logs/MARKET_ORDER_EXAMPLE.md)
- [Limit Order Example](logs/LIMIT_ORDER_EXAMPLE.md)
- [Assessment Report](ASSESSMENT.md)

---

## 💡 Tips

- **Testnet First**: Always test on testnet before mainnet
- **Check Logs**: All actions logged to `logs/trading_bot.log`
- **Use Help**: Run `python cli.py --help` for command details
- **Watch Orders**: Use `cli.py get-open` to monitor positions

---

**Last Updated:** February 20, 2026  
**Status:** ✅ Production Ready
