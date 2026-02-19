# Getting Started Guide

## 🎯 5-Minute Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- Docker & Docker Compose (optional)
- Binance API Keys

### Step 1: Clone & Setup Backend

```bash
# Navigate to project
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your Binance testnet API keys
```

### Step 2: Start Backend

```bash
python main.py
```

✅ Backend running at: http://localhost:8000  
📚 API Docs: http://localhost:8000/api/docs

### Step 3: Setup Frontend

```bash
# In new terminal, navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

✅ Frontend running at: http://localhost:3000

## 🔑 Getting Binance API Keys

### Testnet (Recommended for Development)

1. Go to https://testnet.binancefuture.com
2. Click "Profile" → "API Management"
3. Create new API key with these settings:
   - **Permissions**: Futures trading
   - **Restrictions**: IP whitelist (optional for testnet)
4. Copy `API Key` and `Secret Key`

### Configuration

**backend/.env**:
```env
ENVIRONMENT=testnet
BINANCE_API_KEY=your_testnet_api_key
BINANCE_SECRET_KEY=your_testnet_secret_key
```

## 🚀 Running First Order

### 1. Check API Health
```bash
curl http://localhost:8000/health
```

Response:
```json
{
  "status": "healthy",
  "message": "Trading Bot API is running"
}
```

### 2. Check Account
```bash
curl http://localhost:8000/api/account
```

This retrieves your Binance testnet account balance and positions.

### 3. Create Test Order via UI

1. Open http://localhost:3000
2. Fill order form:
   - Symbol: `BTCUSDT`
   - Side: `BUY`
   - Type: `LIMIT`
   - Quantity: `0.001`
   - Price: `20000`
3. Click **BUY BTCUSDT**
4. Check "Open Orders" table

### 4. Create Order via API

```bash
curl -X POST http://localhost:8000/api/orders/create \
  -H "Content-Type: application/json" \
  -d '{
    "symbol": "BTCUSDT",
    "side": "BUY",
    "order_type": "LIMIT",
    "quantity": 0.001,
    "price": 20000
  }'
```

## 📊 Understanding the Dashboard

### Account Summary Cards
- **Wallet Balance**: Total account balance
- **Unrealized P&L**: Profit/loss from open positions
- **Margin Balance**: Available trading margin
- **Available Balance**: Cash available for orders

### Order Form
- **Symbol**: Trading pair (e.g., BTCUSDT)
- **Side**: BUY (long) or SELL (short)
- **Type**: MARKET (instant) or LIMIT (price-specific)
- **Quantity**: Amount to trade
- **Price**: Only for LIMIT orders

### Open Orders List
- Shows all active orders
- Green for BUY, Red for SELL
- Cancel button to close orders
- Auto-refreshes every 3 seconds

## 🔧 Configuration Guide

### Environment Variables (backend/.env)

| Variable | Meaning | Default |
|----------|---------|---------|
| `ENVIRONMENT` | testnet or mainnet | testnet |
| `BINANCE_API_KEY` | Your Binance API key | None (required) |
| `BINANCE_SECRET_KEY` | Your Binance secret | None (required) |
| `LOG_LEVEL` | DEBUG, INFO, WARNING, ERROR | INFO |
| `API_PORT` | Port to run API on | 8000 |
| `RATE_LIMIT_ORDERS_PER_MINUTE` | Max orders per min | 100 |

### Development Settings

For debugging:
```env
DEBUG=true
LOG_LEVEL=DEBUG
```

For production:
```env
DEBUG=false
LOG_LEVEL=INFO
ENVIRONMENT=mainnet
```

## 🐛 Troubleshooting

### "Connection refused to localhost:8000"
- Make sure backend is running: `cd backend && python main.py`
- Check port 8000 is not in use: `lsof -i :8000`

### "API Key is invalid"
- Verify you're using **testnet** API keys for testnet
- Check `.env` file has correct keys (no extra spaces)
- API key needs Futures trading permission

### "Rate limit exceeded"
- Wait a minute before creating more orders
- Reduce `RATE_LIMIT_ORDERS_PER_MINUTE` in `.env`

### "ModuleNotFoundError: No module named 'fastapi'"
```bash
cd backend
pip install -r requirements.txt
```

### MongoDB Connection Error
Start MongoDB (if using Docker):
```bash
docker run -d -p 27017:27017 mongo:7.0
```

## 💡 Best Practices

### Security
- ✅ Never commit `.env` file to git
- ✅ Use testnet keys for development
- ✅ Never share API keys
- ✅ Enable IP whitelist on Binance (mainnet)

### Development
- ✅ Start with small order sizes
- ✅ Test on testnet first
- ✅ Check API docs at `/api/docs`
- ✅ Monitor logs in `backend/logs/`

### Orders
- ✅ Use LIMIT orders for precision
- ✅ MARKET orders execute immediately
- ✅ Always specify quantity in base asset
- ✅ Testnet 20,000 BTC = ~$1 value

## 📈 Next Steps

### 1. Test Different Order Types
- ✅ Market orders (instant execution)
- ✅ Limit orders (price-specific)
- [ ] Stop-loss orders (future)

### 2. Monitor Positions
- View open positions
- Check unrealized P&L
- Understand leverage impact

### 3. Explore API
- Read API docs at `/api/docs`
- Try different endpoints
- Test rate limiting

### 4. Prepare for Mainnet
- [ ] Complete all tests on testnet
- [ ] Verify security practices
- [ ] Set up monitoring
- [ ] Plan risk management
- [ ] Start with small amounts

## 🚢 Moving to Mainnet

### ⚠️ IMPORTANT: Mainnet Checklist

1. **Enable 2FA** on Binance account
2. **Use strong password**
3. **IP whitelist** API key
4. **Start with small amounts** (e.g., $100)
5. **Test order flow** thoroughly
6. **Monitor closely** first 24 hours
7. **Enable alerts** for large orders

### Configuration Change
```env
ENVIRONMENT=mainnet
BINANCE_API_KEY=your_mainnet_api_key
BINANCE_SECRET_KEY=your_mainnet_secret_key
```

## 📞 Support Resources

- **API Documentation**: http://localhost:8000/api/docs
- **Binance Futures API**: https://binance-docs.github.io/apidocs/futures/en/
- **FastAPI Guide**: https://fastapi.tiangolo.com/
- **Next.js Documentation**: https://nextjs.org/docs/

## 🎓 Learning Path

1. ✅ Understand order types (MARKET, LIMIT)
2. ✅ Test order creation/cancellation
3. ✅ Monitor account & positions
4. ✅ Practice position management
5. ✅ Learn risk management
6. ✅ Test on testnet thoroughly
7. ✅ Deploy to production
8. [ ] Build automated strategies
9. [ ] Integrate machine learning
10. [ ] Scale to multiple accounts

---

**Getting Started Complete!** 🎉

Your trading bot is now ready to use. Start with testnet and explore the platform!
