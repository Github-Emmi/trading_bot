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

#### Backend on Render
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
4. Deploy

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

## 🔒 Security Features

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

### Async-First Design
- All I/O operations are async
- httpx connection pooling
- Non-blocking order processing
- Efficient resource utilization

## 🗄️ Database Schema (MongoDB)

### Collections

#### orders
```javascript
{
  _id: ObjectId,
  user_id: String,
  order_id: Number,
  symbol: String,
  side: "BUY" | "SELL",
  order_type: "MARKET" | "LIMIT",
  quantity: Number,
  price: Number,
  executed_qty: Number,
  status: String,
  created_at: Date,
  updated_at: Date
}
```

#### positions
```javascript
{
  _id: ObjectId,
  user_id: String,
  symbol: String,
  position_amt: Number,
  entry_price: Number,
  mark_price: Number,
  unrealized_profit: Number,
  updated_at: Date
}
```

#### trading_sessions
```javascript
{
  _id: ObjectId,
  user_id: String,
  session_start: Date,
  total_trades: Number,
  total_profit_loss: Number,
  session_end: Date
}
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `ENVIRONMENT` | testnet or mainnet | testnet |
| `BINANCE_API_KEY` | Binance API Key | Required |
| `BINANCE_SECRET_KEY` | Binance Secret Key | Required |
| `LOG_LEVEL` | DEBUG, INFO, WARNING, ERROR | INFO |
| `MONGODB_URL` | MongoDB connection string | localhost:27017 |
| `API_HOST` | API host | 0.0.0.0 |
| `API_PORT` | API port | 8000 |
| `RATE_LIMIT_ORDERS_PER_MINUTE` | Orders per minute | 100 |
| `BINANCE_REQUEST_TIMEOUT` | Request timeout (s) | 30 |
| `MAX_RETRIES` | Retry attempts | 3 |

## 📈 Monitoring & Logging

### Log Output
```json
{
  "timestamp": "2024-02-19T10:30:45.123Z",
  "level": "INFO",
  "logger": "app.services.order_service",
  "message": "Creating order",
  "extra_fields": {
    "symbol": "BTCUSDT",
    "side": "BUY",
    "quantity": 0.001
  }
}
```

### Log Files
- Location: `backend/logs/trading_bot.log`
- Format: JSON (structured for easy parsing)
- Levels: DEBUG, INFO, WARNING, ERROR, CRITICAL

### Health Checks
- API Health: `/health`
- Binance Health: `/health/binance`
- Kubernetes Readiness: `/readiness`

## 🚢 Deployment Checklist

- [ ] Set `ENVIRONMENT=mainnet` for production
- [ ] Configure `BINANCE_API_KEY` and `BINANCE_SECRET_KEY`
- [ ] Set up MongoDB with proper authentication
- [ ] Configure CORS for frontend domain
- [ ] Enable HTTPS on all endpoints
- [ ] Set up rate limiting
- [ ] Configure error tracking (Sentry, etc.)
- [ ] Set up monitoring/alerts
- [ ] Test with testnet first
- [ ] Verify all health checks pass
- [ ] Set up database backups
- [ ] Configure log retention

## 🔄 Future Enhancements

### Short Term
- [x] Market & Limit orders
- [ ] Stop-Loss & Take-Profit
- [ ] OCO (One-Cancels-Other) orders
- [ ] Position management UI

### Medium Term
- [ ] WebSocket market streams
- [ ] Real-time price charts
- [ ] Trading signals/alerts
- [ ] User authentication & multi-account
- [ ] Trading history analytics
- [ ] Performance metrics dashboard

### Long Term
- [ ] Machine learning trade signals
- [ ] Automated trading strategies
- [ ] Risk management module
- [ ] Multi-exchange support
- [ ] Mobile app
- [ ] Community features

## 🐛 Troubleshooting

### Backend Issues

**ModuleNotFoundError: No module named 'fastapi'**
```bash
pip install -r backend/requirements.txt
```

**Connection refused to Binance API**
- Check internet connection
- Verify `BINANCE_API_KEY` and `BINANCE_SECRET_KEY`
- Ensure correct environment (testnet/mainnet)

**Rate limit exceeded**
- Reduce order frequency
- Check `RATE_LIMIT_ORDERS_PER_MINUTE` setting

### Frontend Issues

**API connection refused**
- Verify backend is running
- Check `NEXT_PUBLIC_API_URL` in `.env.local`
- Verify CORS settings in FastAPI app

**React Query errors**
- Clear cache and try again
- Check browser console for detailed errors

## 📧 Support & Documentation

- **API Docs**: http://localhost:8000/api/docs
- **Binance API**: https://binance-docs.github.io/apidocs/futures/en/
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **Next.js Docs**: https://nextjs.org/docs

## 📄 License

MIT License - See LICENSE file for details

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

**Version**: 1.0.0  
**Last Updated**: February 2024  
**Status**: Production Ready
