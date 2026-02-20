# Trading Bot - Production-Ready Binance Futures Platform

A scalable, production-ready trading bot for Binance Futures with real-time order management, account monitoring, and WebSocket-ready architecture.

## 🏗️ Architecture Overview

```
Trading Bot Platform
├── Backend (FastAPI + Python)
│   ├── API Layer (FastAPI routes)
│   ├── Application Layer (Services)
│   ├── Domain Layer (Models)
│   └── Infrastructure Layer (Binance Client)
├── Frontend (Next.js + TypeScript)
│   ├── Pages & Components
│   ├── API Service Layer
│   ├── React Hooks (TanStack Query)
│   └── UI Components (TailwindCSS)
├── Database (MongoDB)
└── Deployment (Docker + Render + Vercel)
```

## 📋 System Requirements

### Backend
- Python 3.10+
- FastAPI 0.104+
- Async-first architecture
- httpx for async HTTP requests
- Structured JSON logging

### Frontend
- Node.js 18+
- Next.js 14+ (App Router)
- TypeScript 5.3+
- TanStack Query 5+
- TailwindCSS 3+

### Infrastructure
- Docker & Docker Compose
- MongoDB 7.0+
- Render (recommended hosting)
- Vercel (frontend hosting)

## 🚀 Quick Start

### Prerequisites
1. Binance API Keys (Testnet or Mainnet)
   - Testnet: https://testnet.binancefuture.com
   - Mainnet: https://www.binance.com/en/account/api-management

2. Environment Setup
   ```bash
   # Backend
   cp backend/.env.example backend/.env
   # Edit backend/.env with your API keys
   
   # Frontend
   cp frontend/.env.example frontend/.env.local
   ```

### Local Development

#### Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your Binance API keys

# Run development server
python main.py
# API available at http://localhost:8000
# Docs available at http://localhost:8000/api/docs
```

#### CLI Usage (Command-Line Interface)

The Trading Bot includes a professional CLI for placing orders directly from the terminal.

```bash
# Show help and available commands
python cli.py --help

# Show current configuration
python cli.py show-config

# Place a MARKET order
python cli.py place-market --symbol BTCUSDT --side BUY --quantity 0.001

# Place a LIMIT order
python cli.py place-limit --symbol ETHUSDT --side SELL --quantity 0.05 --price 2500

# Get order details
python cli.py get-order --symbol BTCUSDT --order-id 4879341234

# List all open orders
python cli.py get-open

# List open orders for specific symbol
python cli.py get-open --symbol BTCUSDT
```

**CLI Features:**
- ✅ Interactive command-line interface using Typer
- ✅ Real-time order placement (MARKET & LIMIT)
- ✅ Input validation with helpful error messages
- ✅ Colorized output with Rich formatting
- ✅ Structured JSON logging
- ✅ Full error handling and retry logic
- ✅ Works on both testnet and mainnet (set in .env)

**Example Output:**
```
📊 Creating MARKET order on TESTNET...
   Symbol: BTCUSDT | Side: BUY | Quantity: 0.001

┌─────────────────────────────────────────┐
│ ✅ MARKET Order Created                  │
│ Order ID: 4879341234                    │
│ Status: FILLED                          │
│ Executed: 0.001 BTC                     │
└─────────────────────────────────────────┘

┌─ Order Details ────────────────────────┐
│ Field           │ Value                 │
│ order_id        │ 4879341234            │
│ symbol          │ BTCUSDT               │
│ side            │ BUY                   │
│ order_type      │ MARKET                │
│ quantity        │ 0.001                 │
│ executed_qty    │ 0.001                 │
│ avg_price       │ 45123.45              │
│ status          │ FILLED                │
└──────────────────────────────────────────┘

✅ Order placed successfully!
📝 Check logs at: logs/trading_bot.log
```

**See Example Log Files:**
- [MARKET Order Example](logs/MARKET_ORDER_EXAMPLE.md)
- [LIMIT Order Example](logs/LIMIT_ORDER_EXAMPLE.md)
- [All Logs](logs/trading_bot_examples.log)

#### Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create environment file
cp .env.example .env.local
# Edit if needed (default API URL is http://localhost:8000)

# Run development server
npm run dev
# UI available at http://localhost:3000
```

#### MongoDB Setup (Local)
```bash
# Using Docker
docker run -d \
  -p 27017:27017 \
  -e MONGO_INITDB_ROOT_USERNAME=admin \
  -e MONGO_INITDB_ROOT_PASSWORD=password \
  mongo:7.0
```

### Production Deployment

#### Using Docker Compose (All Services)
```bash
# Build and start all services
docker-compose up -d

# Verify services
docker-compose ps

# View logs
docker-compose logs -f backend
docker-compose logs -f mongodb
```

<!-- #### Backend on Render
1. Push code to GitHub repository
2. Create new Web Service on Render
3. Connect GitHub repository
4. Configure environment variables:
   - `ENVIRONMENT=mainnet` (or `testnet`)
   - `BINANCE_API_KEY=...`
   - `BINANCE_SECRET_KEY=...`
   - `MONGODB_URL=...`
   - `LOG_LEVEL=INFO`
5. Set build command: `pip install -r backend/requirements.txt`
6. Set start command: `cd backend && uvicorn main:app --host 0.0.0.0 --port 8000`

#### Frontend on Vercel
1. Push code to GitHub
2. Import project on Vercel
3. Configure environment:
   - `NEXT_PUBLIC_API_URL=https://your-render-backend.onrender.com`
4. Deploy -->

## 📚 API Documentation

### Base URL
- **Local**: `http://localhost:8000`
- **Production**: `https://your-backend-domain.com`

### API Docs
- **Swagger UI**: `/api/docs`
- **ReDoc**: `/api/redoc`

### Health Endpoints

#### Check API Health
```bash
GET /health
```

Response:
```json
{
  "status": "healthy",
  "message": "Trading Bot API is running"
}
```

#### Check Binance Connection
```bash
GET /health/binance
```

Response:
```json
{
  "status": "healthy",
  "binance": "connected",
  "environment": "testnet"
}
```

### Order Management

#### Create Order
```bash
POST /api/orders/create

{
  "symbol": "BTCUSDT",
  "side": "BUY",
  "order_type": "LIMIT",
  "quantity": 0.001,
  "price": 45000.0
}
```

#### Create Market Order
```bash
POST /api/orders/create

{
  "symbol": "BTCUSDT",
  "side": "SELL",
  "order_type": "MARKET",
  "quantity": 0.001
}
```

#### Cancel Order
```bash
DELETE /api/orders/cancel

{
  "symbol": "BTCUSDT",
  "order_id": 123456
}
```

#### Get Open Orders
```bash
GET /api/orders/open?symbol=BTCUSDT
```

#### Get Order History
```bash
GET /api/orders/history/BTCUSDT?limit=50&offset=0
```

#### Get Single Order
```bash
GET /api/orders/BTCUSDT/123456
```

### Account Management

#### Get Account Information
```bash
GET /api/account
```

Response:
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

#### Get Positions
```bash
GET /api/account/positions?symbol=BTCUSDT
```

## � CLI Documentation

The Trading Bot CLI provides a professional command-line interface for trading on Binance Futures Testnet.

### CLI Commands Reference

#### Place Market Order
```bash
python cli.py place-market --symbol BTCUSDT --side BUY --quantity 0.001
```

**Parameters:**
- `--symbol`: Trading pair (required) - e.g., BTCUSDT, ETHUSDT
- `--side`: BUY or SELL (required)
- `--quantity`: Order quantity (required, must be > 0)

**Output:**
- ✅ Order details in formatted table
- ✅ Execution price and status for MARKET orders
- Log entry in `logs/trading_bot.log`

---

#### Place Limit Order
```bash
python cli.py place-limit --symbol ETHUSDT --side SELL --quantity 0.05 --price 2500
```

**Parameters:**
- `--symbol`: Trading pair (required) - e.g., BTCUSDT, ETHUSDT
- `--side`: BUY or SELL (required)
- `--quantity`: Order quantity (required, must be > 0)
- `--price`: Limit price (required, must be > 0)

**Output:**
- ✅ Order details in formatted table
- ✅ Limit price and order status
- Log entry in `logs/trading_bot.log`

---

#### Get Order Details
```bash
python cli.py get-order --symbol BTCUSDT --order-id 4879341234
```

**Parameters:**
- `--symbol`: Trading pair (required)
- `--order-id`: Order ID number (required)

**Returns:**
- ✅ Complete order information (status, filled qty, avg price, etc.)

---

#### List Open Orders
```bash
python cli.py get-open
python cli.py get-open --symbol BTCUSDT
```

**Parameters:**
- `--symbol`: Optional filter by trading pair

**Output:**
- ✅ Table with all open orders
- Columns: Order ID, Symbol, Side, Type, Quantity, Price, Status

---

#### Show Configuration
```bash
python cli.py show-config
```

**Displays:**
- Current environment (testnet/mainnet)
- API endpoints and ports
- Logging configuration
- Rate limiting settings

---

### CLI Error Handling

The CLI includes comprehensive error handling:

| Error | Cause | Resolution |
|-------|-------|-----------|
| **Validation Error** | Invalid input (symbol, side, quantity, price) | Check parameter format and values |
| **Binance API Error** | API rejection (insufficient balance, invalid pair) | Check API response code and message |
| **Connection Error** | Network unreachable | Verify internet connection |
| **Timeout Error** | Request took too long | Retry after a moment |
| **Rate Limit** | Too many requests | Built-in backoff handled automatically |

**Example Error Output:**
```
❌ Validation Error
Price required and must be > 0 for LIMIT orders
```

---

### CLI Environment Variables

CLI inherits settings from `.env`:

```bash
# Testnet (default - safest for testing)
ENVIRONMENT=testnet

# Mainnet (production trading - requires caution)
ENVIRONMENT=mainnet

# Binance credentials
BINANCE_API_KEY=your_api_key_here
BINANCE_SECRET_KEY=your_secret_key_here

# Logging
LOG_LEVEL=INFO            # DEBUG, INFO, WARNING, ERROR, CRITICAL
```

---

### CLI Usage Examples

**Example 1: Place a MARKET BUY order on BTCUSDT**
```bash
python cli.py place-market --symbol BTCUSDT --side BUY --quantity 0.001
```

**Example 2: Place a LIMIT SELL order on ETHUSDT**
```bash
python cli.py place-limit --symbol ETHUSDT --side SELL --quantity 0.05 --price 2500
```

**Example 3: Check order status**
```bash
python cli.py get-order --symbol BTCUSDT --order-id 4879341234
```

**Example 4: View all open orders**
```bash
python cli.py get-open
```

**Example 5: Check only open orders for BTCUSDT**
```bash
python cli.py get-open --symbol BTCUSDT
```

---

### Logging Output

All CLI commands are logged to `logs/trading_bot.log` with:
- ✅ Timestamp
- ✅ Log level (INFO, ERROR, WARNING)
- ✅ Request parameters
- ✅ Response status
- ✅ Order execution details

**Example Log Entry:**
```json
{
  "timestamp": "2026-02-20T14:32:45.123456",
  "level": "INFO",
  "logger": "app.cli",
  "message": "Creating MARKET order on testnet...",
  "extra_fields": {
    "symbol": "BTCUSDT",
    "side": "BUY",
    "order_type": "MARKET",
    "quantity": 0.001
  }
}
```

---

### Troubleshooting

**Q: "No module named 'typer'"**
```bash
# Solution: Install requirements
pip install -r requirements.txt
```

**Q: "Invalid API key or signature"**
```bash
# Solution: Verify .env credentials
cat backend/.env
```

**Q: "Rate limit exceeded"**
```bash
# Solution: CLI auto-waits. Alternatively, wait 1 minute before retrying.
```

**Q: CLI shows "Connection error"**
```bash
# Solution: Check internet connection and Binance API status
curl https://testnet.binancefuture.com/fapi/v1/ping
```

---

## �🔒 Security Features

### API Key Management
- **Never commit .env files** to version control
- Use `.env.example` as template
- Keys stored in environment variables only
- Backend-only signing of Binance requests
- No keys exposed to frontend

### Environment Separation
- **Testnet**: Safe testing environment
- **Mainnet**: Production trading (requires confirmation)

### Rate Limiting
- Configurable per-minute limits
- Exponential backoff retry mechanism
- Graceful handling of 429 responses

### Logging & Monitoring
- Structured JSON logs
- Separate log files and console output
- Error tracking and debugging
- Request/response logging

## 📊 Architecture Patterns

### Clean Architecture
```
Presentation Layer (FastAPI Routes)
    ↓
Application Layer (Services)
    ↓
Domain Layer (Models)
    ↓
Infrastructure Layer (Binance Client)
```

### Design Patterns Used
- **Dependency Injection**: Service dependencies injected via FastAPI `Depends()`
- **Repository Pattern**: Data access abstraction (ready for DB integration)
- **Adapter Pattern**: Binance client abstraction
- **Factory Pattern**: App creation via `create_app()`
- **DTO Pattern**: Request/Response models via Pydantic


**Version**: 1.0.0  
**Last Updated**: February 2024  
**Status**: Production Ready
