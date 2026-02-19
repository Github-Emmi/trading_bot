# Architecture Document

## System Architecture

### High-Level Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    Client Applications                       │
│            (Next.js Frontend on Vercel)                     │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTPS
                     │
┌────────────────────▼────────────────────────────────────────┐
│              API Gateway / Reverse Proxy                     │
│                    (Render or Nginx)                        │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│                  FastAPI Backend                            │
│              (Python on Render)                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           Presentation Layer                         │  │
│  │  ┌──────────────────────────────────────────────┐   │  │
│  │  │  FastAPI Routes                              │   │  │
│  │  │  - /api/orders/*                             │   │  │
│  │  │  - /api/account/*                            │   │  │
│  │  │  - /health/*                                 │   │  │
│  │  └──────────────────────────────────────────────┘   │  │
│  └────────────────┬─────────────────────────────────────┘  │
│                   │                                         │
│  ┌────────────────▼─────────────────────────────────────┐  │
│  │       Application / Business Logic Layer             │  │
│  │  ┌──────────────────────────────────────────────┐   │  │
│  │  │  OrderService                                │   │  │
│  │  │  AccountService                              │   │  │
│  │  │  TradingService (future)                     │   │  │
│  │  └──────────────────────────────────────────────┘   │  │
│  └────────────────┬─────────────────────────────────────┘  │
│                   │                                         │
│  ┌────────────────▼─────────────────────────────────────┐  │
│  │           Domain Layer                               │  │
│  │  ┌──────────────────────────────────────────────┐   │  │
│  │  │  Domain Models                               │   │  │
│  │  │  - Order, Position, Account                  │   │  │
│  │  │  - OrderType, OrderSide, OrderStatus         │   │  │
│  │  │  - Validation Rules                          │   │  │
│  │  └──────────────────────────────────────────────┘   │  │
│  └────────────────┬─────────────────────────────────────┘  │
│                   │                                         │
│  ┌────────────────▼─────────────────────────────────────┐  │
│  │       Infrastructure / Data Access Layer            │  │
│  │  ┌──────────────────────────────────────────────┐   │  │
│  │  │  BinanceClient                               │   │  │
│  │  │  - Async HTTP client (httpx)                │   │  │
│  │  │  - Request signing                          │   │  │
│  │  │  - Error handling                           │   │  │
│  │  │  - Retry logic                              │   │  │
│  │  └──────────────────────────────────────────────┘   │  │
│  │  ┌──────────────────────────────────────────────┐   │  │
│  │  │  MongoDB Repository (future)                 │   │  │
│  │  │  - Order persistence                        │   │  │
│  │  │  - Position tracking                        │   │  │
│  │  │  - Session storage                          │   │  │
│  │  └──────────────────────────────────────────────┘   │  │
│  └────────────────┬─────────────────────────────────────┘  │
│                   │                                         │
└───────────────────┼─────────────────────────────────────────┘
                    │
        ┌───────────┴──────────┬──────────────────┐
        │                      │                  │
        ▼                      ▼                  ▼
   ┌─────────┐          ┌──────────┐      ┌────────────┐
   │ Binance │          │ MongoDB  │      │ Logging    │
   │  API    │          │ Database │      │ System     │
   └─────────┘          └──────────┘      └────────────┘
```

## Layer Responsibilities

### 1. Presentation Layer (API Routes)
**Location**: `app/api/`

**Responsibilities**:
- HTTP request/response handling
- Input validation
- Response serialization
- Error mapping

**Components**:
- `orders.py`: Order management endpoints
- `account.py`: Account information endpoints
- `health.py`: Health check endpoints

**Example Flow**:
```
HTTP Request
    ↓
FastAPI Route Handler
    ↓
Input Validation (Pydantic)
    ↓
Service Call
    ↓
Response Formatting
    ↓
HTTP Response
```

### 2. Application Layer (Services)
**Location**: `app/services/`

**Responsibilities**:
- Business logic orchestration
- Service coordination
- Transaction management
- Error handling

**Components**:
- `order_service.py`: Order operations
- `account_service.py`: Account operations

**Patterns**:
- Dependency injection via constructor
- Single responsibility per service
- Transaction-like operations

### 3. Domain Layer (Business Models)
**Location**: `app/models/`

**Responsibilities**:
- Domain entity definitions
- Business rules
- Type safety
- Data validation

**Components**:
- `domain.py`: Core domain models (Order, Position, Account)
- `responses.py`: API response models
- `requests.py`: API request models

**Models**:
```python
class Order:
    symbol: str
    order_id: int
    side: OrderSide
    order_type: OrderType
    status: OrderStatus
    # ... fields

class Account:
    total_wallet_balance: float
    positions: List[Position]
    # ... fields

class Position:
    symbol: str
    position_amt: float
    # ... fields
```

### 4. Infrastructure Layer
**Location**: `app/infrastructure/`

**Responsibilities**:
- External API integration
- Database operations
- Resource management
- Low-level error handling

**Components**:
- `binance_client.py`: Binance API wrapper
  - Async HTTP client management
  - Request signing
  - Response parsing
  - Error handling & retry logic

**Features**:
- Connection pooling
- Exponential backoff
- Rate limiting
- Structured error responses

## Data Flow Patterns

### Order Creation Flow

```
1. HTTP Request (OrderForm)
   └─→ POST /api/orders/create
       {symbol, side, order_type, quantity, price}

2. API Layer (orders.py)
   └─→ Input Validation
   └─→ Create OrderService
   └─→ Call service.create_order()

3. Application Layer (OrderService)
   └─→ Validate inputs
   └─→ Log operation
   └─→ Call binance_client.create_order()
   └─→ Handle errors

4. Infrastructure Layer (BinanceClient)
   └─→ Generate HMAC signature
   └─→ Make async HTTP request
   └─→ Parse response
   └─→ Convert to Order domain model

5. Response Chain
   └─→ OrderService returns Order
   └─→ API Layer converts to OrderResponse
   └─→ JSON serialization
   └─→ HTTP 201 Response to client
```

### Account Fetch Flow

```
1. HTTP Request
   └─→ GET /api/account

2. API Layer
   └─→ Create AccountService
   └─→ Call service.get_account()

3. Application Layer
   └─→ Log operation
   └─→ Call binance_client.get_account()

4. Infrastructure Layer
   └─→ API request to Binance
   └─→ Parse response
   └─→ Convert to Account domain model
   └─→ Extract positions

5. Response
   └─→ AccountResponse format
   └─→ JSON serialization
   └─→ HTTP 200 Response
```

## Error Handling Strategy

### Error Hierarchy
```
Exception
├── TradingBotException (Base)
│   ├── BinanceAPIException
│   │   ├── ConnectionException
│   │   ├── TimeoutException
│   │   └── RateLimitException
│   ├── ValidationException
│   ├── OrderException
│   │   ├── InvalidOrderException
│   │   └── InsufficientBalanceException
```

### Error Flow
```
API Request
    ↓
Service Layer (catches errors)
    ↓
Logs error with context
    ↓
Converts to TradingBotException
    ↓
Middleware catches exception
    ↓
Formats JSON response
    ↓
Returns appropriate HTTP status
```

### Example Error Response
```json
{
  "error": "Validation Error",
  "message": "Quantity must be greater than 0",
  "status": "failed"
}
```

## Async Architecture

### Event Loop
```
Main Event Loop
├── Concurrent Order Requests (non-blocking)
├── Concurrent Account Queries (non-blocking)
├── Market Data Streams (future)
├── Database Operations (async driver)
└── External API Calls (async HTTP client)
```

### Async Implementation
```python
async def create_order(...):
    # Non-blocking Binance API call
    order = await binance_client.create_order(...)
    
    # Non-blocking DB operation
    await db.orders.insert(order)
    
    # Non-blocking logging
    await logger.info(...)
    
    return order
```

### Benefits
- ✅ Handle many concurrent requests
- ✅ No thread overhead
- ✅ Efficient resource usage
- ✅ Better scalability

## Security Architecture

### API Key Protection
```
User Input (HTTPS)
    ↓
Backend .env File
    ↓
Settings Class (in-memory)
    ↓
BinanceClient (never exposed)
    ↓
Request Signing Only
    ↓
Never sent to frontend
```

### Request Signing
```
Timestamp + Parameters
    ↓
HMAC-SHA256
    ↓
Secret Key (backend only)
    ↓
Signed Request to Binance
```

### Environment Separation
```
.env (local, testnet)
    ↓
Docker secrets (production)
    ↓
Render environment variables
    ↓
HTTPS enforced
```

## Deployment Architecture

### Local Development
```
Developer Machine
├── Backend (FastAPI)
│   ├── python main.py
│   ├── Async server
│   └── Logs to console
├── Frontend (Next.js)
│   └── npm run dev
├── MongoDB (Docker)
│   └── docker run mongo:7.0
└── Binance API (Testnet)
    └── Credentials in .env
```

### Production (Render + Vercel)
```
Internet Users
    ↓
┌───────────────────┐
│ Vercel (Frontend) │ (Next.js, serverless)
└────────┬──────────┘
         │
    HTTPS │
         │
┌────────▼──────────┐
│ Render (Backend)  │ (FastAPI, managed)
├───────────────────┤
│ Web Service       │ (Python 3.10+)
├───────────────────┤
│ Managed PostgreSQL│ (MongoDB cluster)
└───────────────────┘
         │
         ▼
    Binance API
```

### Docker Compose (All Local)
```
docker-compose.yml
├── mongodb:7.0
│   └── Port 27017
├── backend:latest
│   └── Port 8000
└── (frontend runs separately)
    └── Port 3000
```

## Scalability Considerations

### Horizontal Scaling
1. **Stateless API**: Services can run in multiple instances
2. **Load Balancing**: Distribute requests across instances
3. **Database**: MongoDB supports sharding
4. **Cache Layer**: Add Redis for frequently accessed data

### Vertical Scaling
1. **Increase instance size** on Render
2. **MySQL/PostgreSQL** for relational data
3. **Read replicas** for high traffic

### Performance Optimizations
1. **Connection pooling** (httpx with limits)
2. **Caching** with Redis (future)
3. **Rate limiting** per IP/user
4. **Query optimization** for MongoDB
5. **Async-first** prevents blocking

## Monitoring & Observability

### Logging Strategy
```
Request Arrives
    ↓
Log: timestamp, method, path
    ↓
Call Service
    ↓
Log: operation details
    ↓
Get Response
    ↓
Log: status, duration
    ↓
Log to File + Console
```

### Structured Logging
```json
{
  "timestamp": "2024-02-19T10:30:45.123Z",
  "level": "INFO",
  "logger": "app.api.orders",
  "message": "Creating order",
  "extra_fields": {
    "symbol": "BTCUSDT",
    "side": "BUY",
    "quantity": 0.001
  }
}
```

### Health Checks
- `/health`: API liveness
- `/health/binance`: Binance connectivity
- `/readiness`: Pod readiness (Kubernetes)

## Future Enhancements

### Phase 1 (Q1 2024)
- [ ] Stop-Loss / Take-Profit orders
- [ ] Order history improvements
- [ ] Advanced position tracking

### Phase 2 (Q2 2024)
- [ ] WebSocket real-time updates
- [ ] Price charts integration
- [ ] User authentication (JWT)

### Phase 3 (Q3 2024)
- [ ] Trading signals/alerts
- [ ] ML-based recommendations
- [ ] Multi-exchange support

### Phase 4 (Q4 2024)
- [ ] Advanced risk management
- [ ] Automated strategies
- [ ] Mobile application

---

**Architecture Version**: 1.0.0  
**Status**: Production Ready  
**Last Updated**: February 2024
